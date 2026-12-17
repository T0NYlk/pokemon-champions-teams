"""Confere se um time (JSON de times/) vale na regulação atual do Champions.

Só usa a biblioteca padrão do Python, então roda sem reportlab.
Usado por scripts/gerar_pdf_time.py antes de gerar o PDF e pela atualização
de segunda (.github/workflows/atualizar-dados.yml) para reconferir todos os times.

Uso:
  python scripts/validar_time.py                 (confere todos os times/*.json)
  python scripts/validar_time.py times/x.json    (confere só esses)
Sai com código 1 se algum time não vale.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(p):
    return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))


DEX = load("data/json/pokemon.json")
ITEMS = load("data/json/items.json")
META = load("data/json/meta.json")


def tid(s):
    return re.sub(r"[^a-z0-9]", "", str(s).lower())


FORMS = {}
for sp in DEX["pokemon"]:
    for f in sp["forms"]:
        FORMS[tid(f["name"])] = (sp, f)

NATURES = {"Lonely": ("atk", "def"), "Brave": ("atk", "spe"), "Adamant": ("atk", "spa"), "Naughty": ("atk", "spd"),
           "Bold": ("def", "atk"), "Relaxed": ("def", "spe"), "Impish": ("def", "spa"), "Lax": ("def", "spd"),
           "Timid": ("spe", "atk"), "Hasty": ("spe", "def"), "Jolly": ("spe", "spa"), "Naive": ("spe", "spd"),
           "Modest": ("spa", "atk"), "Mild": ("spa", "def"), "Quiet": ("spa", "spe"), "Rash": ("spa", "spd"),
           "Calm": ("spd", "atk"), "Gentle": ("spd", "def"), "Sassy": ("spd", "spe"), "Careful": ("spd", "spa")}
STATS = ["hp", "atk", "def", "spa", "spd", "spe"]


# ------------------------------------------------------------------ validação
class Erro(Exception):
    pass


def find_form(name):
    key = tid(name)
    if key in FORMS:
        return FORMS[key]
    # formas só cosméticas (ex.: Tatsugiri-Droopy) -> espécie base
    base = name.rsplit("-", 1)[0]
    if tid(base) in FORMS and "-" in name:
        return FORMS[tid(base)]
    raise Erro(f"Pokémon não existe no Champions (Reg {META['regulation']}): {name}")


def parse_sp(s):
    p = [int(x) for x in str(s).split("/")]
    if len(p) != 6:
        raise Erro(f"SP inválido: {s}")
    return dict(zip(STATS, p))


def validar(time):
    erros = []
    pokes = time.get("pokemon", [])
    if not 4 <= len(pokes) <= 6:
        erros.append(f"o time tem {len(pokes)} Pokémon (precisa de 4 a 6)")
    especies, itens = [], []
    for p in pokes:
        nome = p.get("species", "?")
        try:
            sp_rec, form = find_form(nome)
        except Erro as e:
            erros.append(str(e)); continue
        p["_rec"], p["_form"] = sp_rec, form
        especies.append(sp_rec["id"])
        learn = set(form["learnset"])
        for mv in p.get("moves", []):
            if tid(mv) not in learn:
                erros.append(f"{nome} NÃO aprende {mv} no Champions")
        if len(p.get("moves", [])) != 4:
            erros.append(f"{nome} tem {len(p.get('moves', []))} golpes (precisa de 4)")
        abil = [a["name"] for a in form["abilities"]]
        if p.get("ability") and p["ability"] not in abil:
            erros.append(f"{nome} não tem a habilidade {p['ability']} (tem: {', '.join(abil)})")
        it = p.get("item")
        if it:
            if tid(it) not in ITEMS:
                erros.append(f"item {it} não existe no Champions (Reg {META['regulation']})")
            itens.append(tid(it))
            mega = ITEMS.get(tid(it), {}).get("mega_stone_for")
            if mega:
                base_ok = any(f["required_item"] and tid(f["required_item"]) == tid(it) for f in sp_rec["forms"])
                if not base_ok:
                    erros.append(f"{it} não é Mega Stone de {nome}")
        if p.get("nature") not in NATURES and p.get("nature") not in ("Hardy", "Docile", "Serious", "Bashful", "Quirky"):
            erros.append(f"{nome}: natureza inválida {p.get('nature')}")
        try:
            sp = parse_sp(p.get("sp", ""))
            if any(v < 0 or v > 32 for v in sp.values()):
                erros.append(f"{nome}: SP acima de 32 em algum atributo ({p['sp']})")
            if sum(sp.values()) > 66:
                erros.append(f"{nome}: {sum(sp.values())} SP no total (máx. 66)")
            p["_sp"] = sp
        except (Erro, ValueError):
            erros.append(f"{nome}: SP inválido {p.get('sp')}")
    if len(set(especies)) != len(especies):
        erros.append("Species Clause: espécie repetida no time")
    if len(set(itens)) != len(itens):
        erros.append("Item Clause: item repetido no time")
    if erros:
        raise Erro("O time tem problemas e o PDF não foi gerado:\n- " + "\n- ".join(erros))


def main(args):
    arquivos = args or sorted(glob.glob(os.path.join(ROOT, "times", "*.json")))
    ruins = 0
    for a in arquivos:
        nome = os.path.relpath(a, ROOT)
        try:
            validar(json.load(open(a, encoding="utf-8")))
            print(f"OK  {nome}")
        except Erro as e:
            ruins += 1
            msg = str(e).replace("O time tem problemas e o PDF não foi gerado:", "não vale na regulação atual:")
            print(f"ERRO {nome} {msg}")
    print(f"\n{len(arquivos) - ruins} de {len(arquivos)} times valem na Reg {META['regulation']}.")
    return 1 if ruins else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
