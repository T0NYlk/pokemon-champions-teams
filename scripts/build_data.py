"""Gera a base de dados do Pokémon Champions a partir do Pokémon Showdown.

Uso:  python scripts/build_data.py <pasta-com-os-arquivos-do-showdown> <pasta-de-saida>

A pasta de entrada precisa ter (baixados de github.com/smogon/pokemon-showdown):
  pokedex.ts moves.ts abilities.ts items.ts typechart.ts formats.ts
  text/moves.ts text/abilities.ts text/items.ts
  mod/*.ts   (data/mods/champions)
Nenhum código do Showdown é executado: os arquivos são lidos como dados.
"""
import json
import os
import re
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jsparse import FUNC, UNDEF, load_table  # noqa: E402

SRC, OUT = sys.argv[1], sys.argv[2]
SHOWDOWN_COMMIT = sys.argv[3] if len(sys.argv) > 3 else "desconhecido"


def p(*parts):
    return os.path.join(SRC, *parts)


def to_id(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def merge(base, mod):
    """Apply a Showdown mod entry (inherit: true) over a base entry."""
    out = dict(base or {})
    for k, v in mod.items():
        if k == "inherit":
            continue
        if v is UNDEF:
            out.pop(k, None)
        else:
            out[k] = v
    return out


def clean(v):
    if v in (FUNC, UNDEF):
        return None
    if isinstance(v, dict):
        return {k: clean(x) for k, x in v.items() if x not in (FUNC, UNDEF)}
    if isinstance(v, list):
        return [clean(x) for x in v]
    return v


# ------------------------------------------------------------------ load
dex = load_table(p("pokedex.ts"), "Pokedex")
moves_base = load_table(p("moves.ts"), "Moves")
abil_base = load_table(p("abilities.ts"), "Abilities")
items_base = load_table(p("items.ts"), "Items")
typechart = load_table(p("typechart.ts"), "TypeChart")
moves_text = load_table(p("text", "moves.ts"), "MovesText")
abil_text = load_table(p("text", "abilities.ts"), "AbilitiesText")
items_text = load_table(p("text", "items.ts"), "ItemsText")
mod_moves = load_table(p("mod", "moves.ts"), "Moves")
mod_abil = load_table(p("mod", "abilities.ts"), "Abilities")
mod_items = load_table(p("mod", "items.ts"), "Items")
mod_learn = load_table(p("mod", "learnsets.ts"), "Learnsets")
mod_fd = load_table(p("mod", "formats-data.ts"), "FormatsData")
formats_src = open(p("formats.ts"), encoding="utf-8").read()

moves = {k: merge(v, mod_moves.get(k, {})) for k, v in moves_base.items()}
abilities = {k: merge(v, mod_abil.get(k, {})) for k, v in abil_base.items()}
items = {k: merge(v, mod_items.get(k, {})) for k, v in items_base.items()}


def text_of(table, key, field="shortDesc"):
    t = table.get(key, {})
    champ = t.get("champions", {}) if isinstance(t.get("champions"), dict) else {}
    val = champ.get(field) or t.get(field)
    if field == "shortDesc" and not val:
        val = champ.get("desc") or t.get("desc")
    return (val or "").replace("×", "x")


def champions_pp(pp):
    pp = min(pp, 20)
    return int((pp / 5 + 1) * 4)


# ------------------------------------------------------------------ regulation
def current_regulation():
    regs = re.findall(r'name: "\[Gen 9 Champions\] VGC (\d+) Reg ([A-Z]-[A-Z])"', formats_src)
    years = {r[1]: r[0] for r in regs}
    regs = sorted(years)
    return (regs[-1] if regs else "?"), regs, years


REG, ALL_REGS, REG_YEARS = current_regulation()
FORMAT_ID = f"gen9championsvgc{REG_YEARS.get(REG, '')}reg{REG.replace('-', '').lower()}"


def reg_banlist(reg):
    m = re.search(r'name: "\[Gen 9 Champions\] VGC \d+ Reg ' + re.escape(reg) + r'",(.*?)\n\t\},', formats_src, re.S)
    if not m:
        return []
    b = re.search(r"banlist: \[(.*?)\]", m.group(1), re.S)
    return re.findall(r"'([^']+)'", b.group(1)) if b else []


BAN_CURRENT = {to_id(x) for x in reg_banlist(REG)}
prev = [r for r in ALL_REGS if r < REG]
BAN_PREV = {to_id(x) for x in reg_banlist(prev[-1])} if prev else set()

# ------------------------------------------------------------------ legality
def legal_species(sid):
    fd = mod_fd.get(sid)
    if not fd or fd.get("isNonstandard") is not None or fd.get("tier") == "Illegal":
        return False
    sp = dex.get(sid, {})
    tags = sp.get("tags", [])
    if "Mythical" in tags or "Restricted Legendary" in tags:
        return False
    if sid in BAN_CURRENT or to_id(sp.get("baseSpecies", "")) in BAN_CURRENT and not sp.get("forme"):
        return False
    return sid in dex


legal = [sid for sid in dex if legal_species(sid)]

legal_items = {}
for iid, it in items.items():
    if it.get("isNonstandard") is not None or iid in BAN_CURRENT:
        continue
    if it.get("isPokeball") or it.get("isGem") and iid != "normalgem":
        pass
    legal_items[iid] = it
# Only items the mod explicitly lists are guaranteed to exist in Champions:
# the mod marks every other Gen 9 item as Past. Keep the computed list.

legal_moves = {mid for mid, mv in moves.items() if mv.get("isNonstandard") is None}


def learnset(sid):
    """Moves a species can use in Champions (own entry, else base/changesFrom)."""
    sp = dex[sid]
    cands = [sid]
    if sp.get("changesFrom"):
        cands.append(to_id(sp["changesFrom"]))
    # Megas de formas especiais (ex.: Floette-Mega vem de Floette-Eternal): a forma de origem vem antes da espécie base
    bo = sp.get("battleOnly")
    for b in (bo if isinstance(bo, list) else [bo] if bo else []):
        cands.append(to_id(b))
    if sp.get("baseSpecies"):
        cands.append(to_id(sp["baseSpecies"]))
    for c in cands:
        if c in mod_learn and isinstance(mod_learn[c].get("learnset"), dict):
            out = sorted(m for m in mod_learn[c]["learnset"] if m in legal_moves)
            if out:
                return out
    return []


TYPES = [t for t in typechart]
TYPES_CAP = {t: t.capitalize() for t in TYPES}


def effectiveness(def_types):
    res = {}
    for atk in TYPES:
        mult = 1.0
        for dt in def_types:
            code = typechart[to_id(dt)]["damageTaken"].get(TYPES_CAP[atk], 0)
            mult *= {0: 1, 1: 2, 2: 0.5, 3: 0}[code]
        res[TYPES_CAP[atk]] = mult
    return res


TYPE_PT = {
    "Normal": "Normal", "Fire": "Fogo", "Water": "Água", "Grass": "Grama", "Electric": "Elétrico",
    "Ice": "Gelo", "Fighting": "Lutador", "Poison": "Veneno", "Ground": "Terra", "Flying": "Voador",
    "Psychic": "Psíquico", "Bug": "Inseto", "Rock": "Pedra", "Ghost": "Fantasma", "Dragon": "Dragão",
    "Dark": "Sombrio", "Steel": "Aço", "Fairy": "Fada", "Stellar": "Stellar", "???": "???",
}
CAT_PT = {"Physical": "Físico", "Special": "Especial", "Status": "Status"}
TARGET_PT = {
    "normal": "1 alvo", "any": "1 alvo (qualquer)", "allAdjacentFoes": "2 adversários (área)",
    "allAdjacent": "todos ao redor (inclui aliado)", "self": "si mesmo", "adjacentAlly": "aliado",
    "adjacentAllyOrSelf": "si ou aliado", "adjacentFoe": "1 adversário", "allySide": "seu lado",
    "foeSide": "lado adversário", "all": "campo todo", "allies": "seu time", "randomNormal": "adversário aleatório",
    "scripted": "especial", "allyTeam": "seu time",
}

# Moves people use a lot in Doubles: each Pokémon page lists which of these it does NOT learn.
KEY_VGC_MOVES = [
    "fakeout", "protect", "detect", "helpinghand", "followme", "ragepowder", "tailwind", "trickroom",
    "icywind", "electroweb", "snarl", "partingshot", "uturn", "voltswitch", "flipturn", "knockoff",
    "willowisp", "thunderwave", "nuzzle", "encore", "taunt", "widegaurd", "wideguard", "quickguard",
    "allyswitch", "feint", "suckerpunch", "extremespeed", "aquajet", "bulletpunch", "iceshard",
    "grassyglide", "machpunch", "shadowsneak", "firstimpression", "earthquake", "rockslide", "heatwave",
    "hypervoice", "dazzlinggleam", "muddywater", "surf", "makeitrain", "eruption", "waterspout",
    "closecombat", "drainpunch", "lowkick", "bodypress", "spore", "sleeppowder", "yawn", "haze",
    "clearsmog", "perishsong", "recover", "roost", "slackoff", "swordsdance", "nastyplot", "calmmind",
    "dragondance", "bulkup", "quiverdance", "shellsmash", "bellydrum", "coaching", "lightscreen",
    "reflect", "auroraveil", "substitute", "terablast", "skillswap", "imprison", "lifedew", "pollenpuff",
    "beatup", "decorate", "instruct", "afteryou", "quash", "screech", "scaryface", "faketears", "psychup",
]
KEY_VGC_MOVES = [m for m in dict.fromkeys(KEY_VGC_MOVES) if m in moves]

# ------------------------------------------------------------------ groups
groups = {}  # base species id -> list of species ids (base first)
for sid in legal:
    sp = dex[sid]
    base = to_id(sp.get("baseSpecies", sp["name"]))
    if base not in dex or base not in legal:
        base = sid
    groups.setdefault(base, []).append(sid)
for b in groups:
    groups[b].sort(key=lambda s: (s != b, "mega" in s, s))

# items that make a Mega Evolution
mega_of_item = {}
for sid in legal:
    req = dex[sid].get("requiredItem")
    if req:
        mega_of_item[to_id(req)] = dex[sid]["name"]


def stat_line(bs):
    return " / ".join(str(bs[k]) for k in ("hp", "atk", "def", "spa", "spd", "spe")) + f" (total {sum(bs.values())})"


def lvl50(bs):
    hp_min, hp_max = bs["hp"] + 75, bs["hp"] + 75 + 32
    sp = bs["spe"]
    return {
        "hp": (hp_min, hp_max),
        "spe_min_neg": int((sp + 20) * 0.9),
        "spe_0": sp + 20,
        "spe_max_neutral": sp + 52,
        "spe_max_pos": int((sp + 52) * 1.1),
    }


def move_row(mid):
    mv = moves[mid]
    bp = mv.get("basePower") or 0
    acc = mv.get("accuracy")
    acc = "—" if acc is True else acc
    pr = mv.get("priority", 0)
    return {
        "id": mid,
        "name": mv["name"],
        "type": mv.get("type"),
        "category": mv.get("category"),
        "power": bp if bp else None,
        "accuracy": acc,
        "pp": champions_pp(mv.get("pp", 0)) if not mv.get("noPPBoosts") else mv.get("pp"),
        "priority": pr,
        "target": mv.get("target"),
        "contact": bool((mv.get("flags") or {}).get("contact")),
        "sound": bool((mv.get("flags") or {}).get("sound")),
        "punch": bool((mv.get("flags") or {}).get("punch")),
        "slicing": bool((mv.get("flags") or {}).get("slicing")),
        "bite": bool((mv.get("flags") or {}).get("bite")),
        "description": text_of(moves_text, mid),
    }


def ability_info(name):
    aid = to_id(name)
    return {"name": name, "description": text_of(abil_text, aid), "changed_in_champions": aid in mod_abil}


# ------------------------------------------------------------------ changes vs Scarlet/Violet
def move_changes():
    out = []
    for mid, m in mod_moves.items():
        b = moves_base.get(mid, {})
        if m.get("isNonstandard") == "Past" or mid not in legal_moves:
            continue
        diffs = []
        for f in ("basePower", "accuracy", "pp", "priority", "type", "category", "target"):
            if f in m and m[f] not in (FUNC, UNDEF) and m[f] != b.get(f):
                if f == "pp":
                    diffs.append(f"PP (escala Champions): {champions_pp(b.get('pp', 0))} → {champions_pp(m[f])}")
                elif f == "accuracy" and m[f] is True:
                    diffs.append(f"precisão: {b.get(f)} → nunca erra")
                else:
                    diffs.append(f"{f}: {b.get(f)} → {m[f]}")
        if "flags" in m and m["flags"] != b.get("flags"):
            nb, nm = set((b.get("flags") or {})), set(m["flags"] or {})
            if nm - nb:
                diffs.append("ganhou flags: " + ", ".join(sorted(nm - nb)))
            if nb - nm:
                diffs.append("perdeu flags: " + ", ".join(sorted(nb - nm)))
        if any(v == FUNC or v == UNDEF for k, v in m.items() if k not in ("inherit",)):
            diffs.append("efeito alterado (ver descrição)")
        champ_txt = moves_text.get(mid, {}).get("champions") if isinstance(moves_text.get(mid, {}).get("champions"), dict) else None
        out.append({
            "move": moves[mid]["name"],
            "changes": diffs or ["ajuste interno"],
            "description_champions": text_of(moves_text, mid),
            "description_sv": moves_text.get(mid, {}).get("shortDesc", ""),
            "has_champions_text": bool(champ_txt),
        })
    return sorted(out, key=lambda x: x["move"])


def ability_changes():
    out = []
    for aid in mod_abil:
        if aid not in abilities:
            continue
        out.append({
            "ability": abilities[aid]["name"],
            "description_champions": text_of(abil_text, aid),
            "description_sv": abil_text.get(aid, {}).get("shortDesc", ""),
            "new_in_champions": abil_base.get(aid, {}).get("isNonstandard") is not None,
        })
    return sorted(out, key=lambda x: x["ability"])


# ------------------------------------------------------------------ build records
records = {}
for base, sids in groups.items():
    forms = []
    for sid in sids:
        sp = dex[sid]
        abil = sp.get("abilities", {})
        forms.append({
            "id": sid,
            "name": sp["name"],
            "is_mega": bool(sp.get("requiredItem")) and "Mega" in (sp.get("forme") or ""),
            "required_item": sp.get("requiredItem"),
            "battle_only": sp.get("battleOnly"),
            "types": sp["types"],
            "base_stats": sp["baseStats"],
            "abilities": [
                {**ability_info(abil[k]), "slot": "oculta (Hidden)" if k == "H" else ("especial" if k == "S" else k)}
                for k in ("0", "1", "H", "S") if k in abil
            ],
            "weight_kg": sp.get("weightkg"),
            "effectiveness": effectiveness(sp["types"]),
            "learnset": learnset(sid),
            "tags": sp.get("tags", []),
        })
    records[base] = {
        "id": base,
        "name": dex[base]["name"],
        "num": dex[base]["num"],
        "new_this_regulation": base in BAN_PREV,
        "forms": forms,
    }

# ------------------------------------------------------------------ writers
os.makedirs(os.path.join(OUT, "pokemon"), exist_ok=True)
os.makedirs(os.path.join(OUT, "json"), exist_ok=True)
for f in os.listdir(os.path.join(OUT, "pokemon")):
    if f.endswith(".md"):
        os.remove(os.path.join(OUT, "pokemon", f))

now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
HEADER = (f"> Gerado automaticamente em {now} a partir do Pokémon Showdown "
          f"(mod `champions`, commit `{SHOWDOWN_COMMIT[:10]}`). Regulação atual: **Reg {REG}**. "
          "Não edite à mão: rode o workflow de atualização.\n")


def fmt_mult(x):
    return {0: "0x", 0.25: "¼x", 0.5: "½x", 1: "1x", 2: "2x", 4: "4x"}.get(x, f"{x}x")


def eff_block(eff):
    groups_ = {}
    for t, m in eff.items():
        if t in ("Stellar", "???"):
            continue
        groups_.setdefault(m, []).append(TYPE_PT[t])
    lines = []
    for m in (4, 2, 0.5, 0.25, 0):
        if m in groups_:
            lines.append(f"- **{fmt_mult(m)}**: {', '.join(groups_[m])}")
    return "\n".join(lines)


_EFEITO_MUDOU = None


def efeito_mudou(name):
    """Golpes cujo efeito (texto) é diferente de Scarlet/Violet: esses mantêm o texto na ficha."""
    global _EFEITO_MUDOU
    if _EFEITO_MUDOU is None:
        _EFEITO_MUDOU = {c["move"] for c in move_changes()
                         if c["description_champions"] != c["description_sv"]
                         or any("efeito alterado" in d for d in c["changes"])}
    return name in _EFEITO_MUDOU


def move_table(mids):
    # Ficha enxuta: sem o texto de efeito de cada golpe (ele está em data/moves.md), exceto quando o
    # efeito mudou no Champions. Economiza ~1/4 dos tokens a cada ficha lida.
    rows = [move_row(m) for m in mids]
    rows.sort(key=lambda r: (r["type"], r["category"] == "Status", r["name"]))
    out = ["| Golpe | Tipo | Cat. | Poder | Prec. | PP | Prior. | Alvo | Notas |", "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        flags = [x for x, on in (("contato", r["contact"]), ("som", r["sound"]), ("soco", r["punch"]),
                                 ("corte", r["slicing"]), ("mordida", r["bite"])) if on]
        eff = f"**Champions:** {r['description'].replace('|', '/')}" if efeito_mudou(r["name"]) else ""
        if flags:
            eff = (eff + " " if eff else "") + f"_[{', '.join(flags)}]_"
        pr = f"+{r['priority']}" if r["priority"] > 0 else str(r["priority"])
        out.append(f"| {r['name']} | {TYPE_PT[r['type']]} | {CAT_PT[r['category']]} | {r['power'] or '—'} | "
                   f"{r['accuracy']} | {r['pp']} | {pr} | {TARGET_PT.get(r['target'], r['target'])} | {eff} |")
    return "\n".join(out)


def write(path, text):
    with open(os.path.join(OUT, path), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def slug(name):
    return to_id(name)


# per-Pokémon pages
for base, rec in sorted(records.items(), key=lambda kv: kv[1]["num"]):
    main = rec["forms"][0]
    L = [f"# {rec['name']} (#{rec['num']})", "", HEADER]
    if rec["new_this_regulation"]:
        L.append(f"**Novo na Reg {REG}.**\n")
    for form in rec["forms"]:
        title = form["name"]
        L.append(f"## {title}" + (f" — Mega (item: {form['required_item']})" if form["is_mega"] else ""))
        L.append("")
        L.append(f"- **Tipos:** {' / '.join(TYPE_PT[t] for t in form['types'])} ({' / '.join(form['types'])})")
        bs = form["base_stats"]
        L.append(f"- **Stats base (PV/Atq/Def/AtqEsp/DefEsp/Vel):** {stat_line(bs)}")
        s50 = lvl50(bs)
        L.append(f"- **No nível 50:** PV {s50['hp'][0]}–{s50['hp'][1]} · Velocidade: {s50['spe_min_neg']} (natureza −, 0 SP) · "
                 f"{s50['spe_0']} (0 SP) · {s50['spe_max_neutral']} (32 SP neutra) · **{s50['spe_max_pos']}** (32 SP, natureza +)")
        L.append(f"- **Peso:** {form['weight_kg']} kg (afeta Low Kick, Grass Knot, Heavy Slam, Heat Crash)")
        L.append("- **Habilidades:**")
        for a in form["abilities"]:
            ch = " ⚠️ _alterada no Champions_" if a["changed_in_champions"] else ""
            L.append(f"  - **{a['name']}** ({a['slot']}): {a['description']}{ch}")
        L.append("- **Efetividade dos tipos contra ele** (sem considerar habilidade):")
        L.append(eff_block(form["effectiveness"]))
        L.append("")
    lset = main["learnset"]
    L.append(f"## Golpes que aprende no Champions ({len(lset)})")
    L.append("")
    if any(f["learnset"] != lset for f in rec["forms"][1:] if not f["is_mega"]):
        L.append("_Algumas formas têm listas diferentes; veja abaixo._\n")
    L.append("Megas usam os mesmos golpes da forma base. Esta lista é completa: **se um golpe não está aqui, este Pokémon NÃO aprende no Champions.** "
             "O efeito de cada golpe está em `data/moves.md`; aqui só aparece quando mudou no Champions.\n")
    L.append(move_table(lset))
    L.append("")
    for f in rec["forms"][1:]:
        if not f["is_mega"] and f["learnset"] != lset:
            L.append(f"### Golpes de {f['name']} ({len(f['learnset'])})\n")
            L.append(move_table(f["learnset"]))
            L.append("")
    missing = [moves[m]["name"] for m in KEY_VGC_MOVES if m not in lset and m in legal_moves]
    L.append("## Golpes comuns em Doubles que ele NÃO aprende")
    L.append("")
    L.append(", ".join(missing) if missing else "—")
    L.append("")
    write(os.path.join("pokemon", f"{slug(rec['name'])}.md"), "\n".join(L))

# index
idx = ["# Índice de Pokémon legais no Champions", "", HEADER,
       f"Total: **{len(records)} espécies** ({len(legal)} contando formas e Megas).", "",
       "| # | Pokémon | Tipos | PV/Atq/Def/AtqEsp/DefEsp/Vel | Habilidades | Vel. máx (+) | Megas/formas |",
       "|---|---|---|---|---|---|---|"]
for base, rec in sorted(records.items(), key=lambda kv: kv[1]["num"]):
    m = rec["forms"][0]
    others = ", ".join(f["name"] for f in rec["forms"][1:]) or "—"
    nm = f"[{rec['name']}](pokemon/{slug(rec['name'])}.md)" + (" 🆕" if rec["new_this_regulation"] else "")
    idx.append(f"| {rec['num']} | {nm} | {'/'.join(m['types'])} | {stat_line(m['base_stats'])} | "
               f"{', '.join(a['name'] + (' (H)' if 'oculta' in a['slot'] else '') for a in m['abilities'])} | "
               f"{lvl50(m['base_stats'])['spe_max_pos']} | {others} |")
idx.append("")
idx.append("## Megas")
idx.append("")
idx.append("| Mega | Item | Tipos | Stats | Habilidade | Vel. máx (+) |")
idx.append("|---|---|---|---|---|---|")
for base, rec in sorted(records.items(), key=lambda kv: kv[1]["num"]):
    for f in rec["forms"]:
        if f["is_mega"]:
            idx.append(f"| {f['name']} | {f['required_item']} | {'/'.join(f['types'])} | {stat_line(f['base_stats'])} | "
                       f"{', '.join(a['name'] for a in f['abilities'])} | {lvl50(f['base_stats'])['spe_max_pos']} |")
write("pokemon-index.md", "\n".join(idx) + "\n")

# speed tiers
sp_rows = []
for rec in records.values():
    for f in rec["forms"]:
        sp_rows.append((lvl50(f["base_stats"]), f["name"], f["base_stats"]["spe"]))
sp_rows.sort(key=lambda r: -r[2])
st = ["# Speed tiers (nível 50, Champions)", "", HEADER,
      "Fórmula do Champions: Velocidade = base + 20 + SP; natureza + multiplica por 1,1 (arredonda para baixo). "
      "IVs são sempre 31. Tailwind dobra; Electroweb/Icy Wind = ×2/3 por uso; paralisia = ×0,5; Choice Scarf = ×1,5.", "",
      "| Pokémon | Base | Natureza − / 0 SP | Neutra 0 SP | Neutra 32 SP | **+ 32 SP** | + 32 SP com Scarf | +32 SP no Tailwind |",
      "|---|---|---|---|---|---|---|---|"]
for s, name, base in sp_rows:
    st.append(f"| {name} | {base} | {s['spe_min_neg']} | {s['spe_0']} | {s['spe_max_neutral']} | **{s['spe_max_pos']}** | "
              f"{int(s['spe_max_pos'] * 1.5)} | {s['spe_max_pos'] * 2} |")
write("speed-tiers.md", "\n".join(st) + "\n")

# moves
learners = {}
for rec in records.values():
    names = set()
    for f in rec["forms"]:
        for m in f["learnset"]:
            learners.setdefault(m, set()).add(rec["name"])
used_moves = sorted(learners, key=lambda m: moves[m]["name"])
mv = ["# Golpes do Champions (valores já com as mudanças do Champions)", "", HEADER,
      "PP já está no sistema do Champions. Só aparecem golpes que algum Pokémon legal aprende.", "",
      "| Golpe | Tipo | Cat. | Poder | Prec. | PP | Prior. | Alvo | Efeito | Nº de usuários |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for m in used_moves:
    r = move_row(m)
    pr = f"+{r['priority']}" if r["priority"] > 0 else str(r["priority"])
    mv.append(f"| {r['name']} | {TYPE_PT[r['type']]} | {CAT_PT[r['category']]} | {r['power'] or '—'} | {r['accuracy']} | "
              f"{r['pp']} | {pr} | {TARGET_PT.get(r['target'], r['target'])} | {r['description'].replace('|', '/')} | {len(learners[m])} |")
write("moves.md", "\n".join(mv) + "\n")

ml = ["# Quem aprende cada golpe (índice reverso)", "", HEADER,
      "Use para responder \"quem tem Fake Out / Tailwind / Trick Room...\". A lista de cada golpe é completa.", ""]
for m in used_moves:
    ml.append(f"## {moves[m]['name']} ({TYPE_PT[moves[m]['type']]}, {CAT_PT[moves[m]['category']]}) — {len(learners[m])}")
    ml.append(", ".join(sorted(learners[m])))
    ml.append("")
write("move-learners.md", "\n".join(ml))

# compact learnsets
cl = ["# Learnsets compactos (todos os Pokémon, uma linha cada)", "", HEADER,
      "Lista completa: se o golpe não aparece na linha do Pokémon, ele não aprende no Champions.", ""]
for rec in sorted(records.values(), key=lambda r: r["num"]):
    f = rec["forms"][0]
    cl.append(f"**{rec['name']}** ({'/'.join(f['types'])}): " + ", ".join(moves[m]["name"] for m in f["learnset"]))
    for o in rec["forms"][1:]:
        if not o["is_mega"] and o["learnset"] != f["learnset"]:
            cl.append(f"**{o['name']}** ({'/'.join(o['types'])}): " + ", ".join(moves[m]["name"] for m in o["learnset"]))
    cl.append("")
write("learnsets-compact.md", "\n".join(cl))

# abilities
used_abil = {}
for rec in records.values():
    for f in rec["forms"]:
        for a in f["abilities"]:
            used_abil.setdefault(a["name"], set()).add(f["name"])
ab = ["# Habilidades (texto do Champions quando difere)", "", HEADER,
      "| Habilidade | Efeito | Alterada no Champions? | Quem tem |", "|---|---|---|---|"]
for name in sorted(used_abil):
    aid = to_id(name)
    ab.append(f"| {name} | {text_of(abil_text, aid).replace('|', '/')} | {'⚠️ sim' if aid in mod_abil else ''} | {', '.join(sorted(used_abil[name]))} |")
write("abilities.md", "\n".join(ab) + "\n")

# items
it = ["# Itens disponíveis no Champions", "", HEADER,
      f"Lista dos itens que existem na Reg {REG}. **Item Clause:** cada item só pode aparecer uma vez no time.", "",
      "| Item | Efeito | Observação |", "|---|---|---|"]
for iid, item in sorted(legal_items.items(), key=lambda kv: kv[1]["name"]):
    obs = []
    if iid in mega_of_item:
        obs.append(f"Mega Stone → {mega_of_item[iid]}")
    if iid in BAN_PREV:
        obs.append(f"novo/voltou na Reg {REG}")
    it.append(f"| {item['name']} | {text_of(items_text, iid).replace('|', '/')} | {'; '.join(obs)} |")
write("items.md", "\n".join(it) + "\n")

# Champions changes
mc, ac = move_changes(), ability_changes()
ch = ["# Mudanças do Champions em relação a Scarlet/Violet (detectadas no código do Showdown)", "", HEADER,
      "Golpes e habilidades que funcionam diferente no Champions. Sempre use estes valores, nunca os de SV.", "",
      "## Golpes alterados", "", "| Golpe | O que mudou | Texto no Champions | Texto em SV |", "|---|---|---|---|"]
for c in mc:
    ch.append(f"| {c['move']} | {'; '.join(c['changes'])} | {c['description_champions']} | {c['description_sv']} |")
ch += ["", "## Habilidades alteradas ou novas", "", "| Habilidade | Texto no Champions | Texto em SV | Nova? |", "|---|---|---|---|"]
for c in ac:
    ch.append(f"| {c['ability']} | {c['description_champions']} | {c['description_sv']} | {'sim' if c['new_in_champions'] else ''} |")
ch += ["", "## Regras gerais do sistema (Champions)", "",
       "- PP: todos os golpes usam a escala do Champions (máx. 20). Conversão: 5→8, 10→12, 15→16, 20+→20.",
       "- Stats no nível 50: PV = base + 75 + SP; outros = (base + 20 + SP) × natureza. 66 SP no total, máx. 32 por stat. IVs sempre 31.",
       "- Paralisia: 1/8 de chance de não agir (em SV é 1/4). Sono: dura 2 ou 3 turnos (1/3 de chance de acordar no 2º). Congelamento: no máx. 3 turnos, 1/4 de chance de descongelar por turno.",
       "- Commander: golpes mirados no Tatsugiri que está dentro do Dondozo são redirecionados para outro alvo; golpes em área ignoram o Tatsugiri antes do cálculo, então o Dondozo leva o dano sem a redução de área (0,75x).",
       "- Mega Evolução não se desfaz quando o Pokémon desmaia. Uma Mega por batalha.",
       "- Trick Room: sem o \"underflow\" de velocidade (Pokémon muito rápidos não viram mais rápidos sob TR).",
       ""]
write("champions-changes.md", "\n".join(ch))

# regulation
regmd = ["# Regulação atual", "", HEADER, f"- **Formato atual:** Reg {REG} (Doubles VGC, nível 50, traz 6 e escolhe 4).",
         "- **Regras (Flat Rules do Showdown):** Species Clause, Item Clause (1 de cada), Adjust Level 50, sem Míticos nem Lendários restritos, uma Mega por batalha.",
         f"- **Pokémon legais:** {len(records)} espécies. Lista em `pokemon-index.md`.",
         f"- **Novos nesta regulação** (banidos na anterior, Reg {prev[-1] if prev else '?'}):",
         "  " + ", ".join(sorted({dex[x]['name'] if x in dex else (items[x]['name'] if x in items else x) for x in BAN_PREV})),
         ""]
write("regulation.md", "\n".join(regmd))

# json
json.dump({"generated": now, "regulation": REG, "showdown_commit": SHOWDOWN_COMMIT,
           "pokemon": [{**r, "forms": [{k: v for k, v in f.items() if k != "effectiveness"} for f in r["forms"]]}
                       for r in sorted(records.values(), key=lambda r: r["num"])]},
          open(os.path.join(OUT, "json", "pokemon.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({m: {**move_row(m), "learned_by": sorted(learners[m])} for m in used_moves},
          open(os.path.join(OUT, "json", "moves.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({iid: {"name": i["name"], "description": text_of(items_text, iid), "mega_stone_for": mega_of_item.get(iid)}
           for iid, i in legal_items.items()},
          open(os.path.join(OUT, "json", "items.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
json.dump({"generated": now, "regulation": REG, "format_id": FORMAT_ID, "showdown_commit": SHOWDOWN_COMMIT,
           "species": len(records), "forms": len(legal), "moves": len(used_moves), "items": len(legal_items)},
          open(os.path.join(OUT, "json", "meta.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

print(f"Reg {REG}: {len(records)} espécies, {len(legal)} formas, {len(used_moves)} golpes, {len(legal_items)} itens")
