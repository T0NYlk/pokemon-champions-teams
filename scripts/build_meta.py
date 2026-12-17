"""Gera meta/uso-showdown.md a partir das estatísticas mensais do Smogon (smogon.com/stats).

Uso: python scripts/build_meta.py <data/json/meta.json> <pasta-meta>

Procura o mês mais recente com dados do formato da regulação atual. Se a regulação
atual ainda não tem um mês completo de dados, usa a regulação anterior e avisa.
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone

META_JSON, OUT = sys.argv[1], sys.argv[2]
info = json.load(open(META_JSON, encoding="utf-8"))
fmt = info["format_id"]
JD = os.path.dirname(META_JSON)
NAMES = {}
for f in ("moves.json", "items.json"):
    for k, v in json.load(open(os.path.join(JD, f), encoding="utf-8")).items():
        NAMES[k] = v["name"]
for p in json.load(open(os.path.join(JD, "pokemon.json"), encoding="utf-8"))["pokemon"]:
    for fm in p["forms"]:
        for a in fm["abilities"]:
            NAMES[re.sub(r"[^a-z0-9]", "", a["name"].lower())] = a["name"]


def nm(k):
    return NAMES.get(k, k)
BASE = "https://www.smogon.com/stats/"
UA = {"User-Agent": "pokemon-champions-db (github actions)"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read().decode("utf-8")


months = sorted(re.findall(r'href="(\d{4}-\d{2})/"', get(BASE)), reverse=True)[:4]


def find(fmt_prefix):
    for m in months:
        listing = get(f"{BASE}{m}/chaos/")
        for cutoff in (1760, 1630, 1500, 0):
            name = f"{fmt_prefix}-{cutoff}.json"
            if f'href="{name}"' in listing:
                d = json.loads(get(f"{BASE}{m}/chaos/{name}"))
                if cutoff and d["info"]["number of battles"] < 20000:
                    continue
                return m, cutoff, d
    return None


found = find(fmt)
fallback_note = ""
if not found:
    # previous regulation: same year, previous letter
    reg = info["regulation"]
    prev_fmt = None
    if reg[-1].upper() > "A":
        prev_letter = chr(ord(reg[-1]) - 1)
        prev_fmt = re.sub(r"reg[a-z]{2}$", f"reg{reg[0].lower()}{prev_letter.lower()}", fmt)
        found = find(prev_fmt)
    if not found:
        # Reg *-A (não há letra anterior) ou anterior sem dados: usa o formato do mesmo
        # jogo mais recente que tenha estatística
        base = re.sub(r"reg[a-z]{2}$", "reg", fmt)
        for m in months:
            nomes = sorted(set(re.findall(rf'href="({re.escape(base)}[a-z]{{2}})-\d+\.json"',
                                          get(f"{BASE}{m}/chaos/"))) - {fmt}, reverse=True)
            if nomes:
                prev_fmt = nomes[0]
                found = find(prev_fmt)
                break
    fallback_note = (f"⚠️ **A Reg {reg} ainda não tem um mês completo de estatísticas.** "
                     f"Os números abaixo são da regulação anterior ({prev_fmt}) e servem só como ponto de partida. "
                     "Para o meta desta semana, consulte Pikalytics (pikalytics.com) na hora de montar o time.\n")
if not found:
    sys.exit("nenhuma estatística encontrada")

month, cutoff, d = found
data = d["data"]
total_battles = d["info"]["number of battles"]


def top(dct, total, n, fmt_key=lambda k: k):
    items = sorted(dct.items(), key=lambda kv: -kv[1])[:n]
    return ", ".join(f"{fmt_key(k)} {100 * v / total:.0f}%" for k, v in items if total and 100 * v / total >= 1)


ranked = sorted(data.items(), key=lambda kv: -kv[1]["usage"])
now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
L = [f"# Uso no Showdown — {d['info']['metagame']} ({month}, rating ≥ {cutoff})", "",
     f"> Gerado automaticamente em {now} a partir de smogon.com/stats/{month}/. {total_battles:,} batalhas. "
     "Atualiza sozinho todo mês. Porcentagens de golpes/itens/parceiros são sobre os times que usaram o Pokémon.\n",
     fallback_note,
     "## Ranking de uso (top 60)", "", "| # | Pokémon | Uso |", "|---|---|---|"]
for i, (name, x) in enumerate(ranked[:60], 1):
    L.append(f"| {i} | {name} | {100 * x['usage']:.1f}% |")
L += ["", "## Sets mais comuns (top 40)", ""]
for name, x in ranked[:40]:
    tot = sum(x["Abilities"].values()) or 1
    L.append(f"### {name} — {100 * x['usage']:.1f}%")
    L.append(f"- **Itens:** {top(x['Items'], tot, 6, nm)}")
    L.append(f"- **Habilidades:** {top(x['Abilities'], tot, 3, nm)}")
    L.append(f"- **Golpes:** {top(x['Moves'], tot, 10, nm)}")
    L.append(f"- **Spreads (natureza:PV/Atq/Def/AtqEsp/DefEsp/Vel em SP):** {top(x['Spreads'], tot, 4)}")
    L.append(f"- **Parceiros:** {top(x['Teammates'], tot, 8)}")
    L.append("")
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "uso-showdown.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

# ---------------------------------------------------------------- sets do meta para a calculadora
MOVES_INFO = json.load(open(os.path.join(JD, "moves.json"), encoding="utf-8"))
ITEMS_INFO = json.load(open(os.path.join(JD, "items.json"), encoding="utf-8"))
LEGAL = {re.sub(r"[^a-z0-9]", "", f["name"].lower())
         for p in json.load(open(os.path.join(JD, "pokemon.json"), encoding="utf-8"))["pokemon"] for f in p["forms"]}
tid = lambda s: re.sub(r"[^a-z0-9]", "", str(s).lower())

sets = []
for name, x in ranked:
    if len(sets) >= 80:
        break
    if tid(name) not in LEGAL:
        continue
    tot = sum(x["Abilities"].values()) or 1
    spread = max(x["Spreads"].items(), key=lambda kv: kv[1])[0] if x["Spreads"] else "Hardy:0/0/0/0/0/0"
    nature, sp = spread.split(":")
    item = next((k for k, _ in sorted(x["Items"].items(), key=lambda kv: -kv[1]) if k in ITEMS_INFO), None)
    ability = max(x["Abilities"].items(), key=lambda kv: kv[1])[0] if x["Abilities"] else None
    moves_sorted = sorted(x["Moves"].items(), key=lambda kv: -kv[1])
    ataques = [MOVES_INFO[m]["name"] for m, w in moves_sorted
               if m in MOVES_INFO and MOVES_INFO[m]["category"] != "Status" and w / tot >= 0.15][:4]
    sets.append({
        "species": name, "uso": round(100 * x["usage"], 1), "nature": nature, "sp": sp,
        "item": ITEMS_INFO[item]["name"] if item else None, "ability": nm(ability) if ability else None,
        "golpes_de_ataque": ataques, "fonte": f"smogon {d['info']['metagame']} {month}",
    })

extra_path = os.path.join(OUT, "meta-sets-extra.json")
if os.path.exists(extra_path):
    have = {tid(s["species"]) for s in sets}
    for e in json.load(open(extra_path, encoding="utf-8"))["sets"]:
        if tid(e["species"]) not in have and tid(e["species"]) in LEGAL:
            sets.append({**e, "fonte": e.get("fonte", "manual (meta-sets-extra.json)")})

json.dump({"gerado": now, "formato": d["info"]["metagame"], "mes": month,
           "aviso": fallback_note.replace("*", "").strip() or None, "sets": sets},
          open(os.path.join(OUT, "meta-sets.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(f"meta-sets: {len(sets)} sets")
print(f"meta: {d['info']['metagame']} {month} cutoff {cutoff}, {len(data)} Pokémon")
