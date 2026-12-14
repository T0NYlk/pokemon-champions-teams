"""Gera o PDF de apresentação de um time (estilo análise do CybertronVGC).

Uso:
  pip install reportlab          (uma vez)
  python scripts/gerar_pdf_time.py times/<nome>.json  [saida.pdf]

O JSON segue docs/pdf-do-time.md. Antes de gerar, o script CONFERE:
  - Pokémon, golpes, habilidades e itens existem no Champions (data/json);
  - Species Clause, Item Clause, SP (máx. 32 por atributo, 66 no total);
  - cálculos de dano são rodados agora pela calculadora do projeto (node calc/calc.js).
Se algo estiver errado, o PDF NÃO é gerado e o erro é mostrado.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.request
from datetime import date

from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table,
                                TableStyle)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(tempfile.gettempdir(), "champions-sprites")

# ------------------------------------------------------------------ fontes
FONT, FONT_B = "Helvetica", "Helvetica-Bold"
for reg, bold in (("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
                  ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf")):
    if os.path.exists(reg) and os.path.exists(bold):
        pdfmetrics.registerFont(TTFont("Corpo", reg))
        pdfmetrics.registerFont(TTFont("Corpo-B", bold))
        from reportlab.pdfbase.pdfmetrics import registerFontFamily
        registerFontFamily("Corpo", normal="Corpo", bold="Corpo-B", italic="Corpo", boldItalic="Corpo-B")
        FONT, FONT_B = "Corpo", "Corpo-B"
        break

# ------------------------------------------------------------------ dados
def load(p):
    return json.load(open(os.path.join(ROOT, p), encoding="utf-8"))


DEX = load("data/json/pokemon.json")
ITEMS = load("data/json/items.json")
MOVES = load("data/json/moves.json")
META = load("data/json/meta.json")


def tid(s):
    return re.sub(r"[^a-z0-9]", "", str(s).lower())


FORMS = {}
for sp in DEX["pokemon"]:
    for f in sp["forms"]:
        FORMS[tid(f["name"])] = (sp, f)

TYPE_COLORS = {
    "Normal": "#A8A77A", "Fire": "#EE8130", "Water": "#6390F0", "Electric": "#F7D02C", "Grass": "#7AC74C",
    "Ice": "#96D9D6", "Fighting": "#C22E28", "Poison": "#A33EA1", "Ground": "#E2BF65", "Flying": "#A98FF3",
    "Psychic": "#F95587", "Bug": "#A6B91A", "Rock": "#B6A136", "Ghost": "#735797", "Dragon": "#6F35FC",
    "Dark": "#705746", "Steel": "#B7B7CE", "Fairy": "#D685AD",
}
TYPE_PT = {"Normal": "Normal", "Fire": "Fogo", "Water": "Água", "Electric": "Elétrico", "Grass": "Grama", "Ice": "Gelo",
           "Fighting": "Lutador", "Poison": "Veneno", "Ground": "Terra", "Flying": "Voador", "Psychic": "Psíquico",
           "Bug": "Inseto", "Rock": "Pedra", "Ghost": "Fantasma", "Dragon": "Dragão", "Dark": "Sombrio", "Steel": "Aço",
           "Fairy": "Fada"}
T = list(TYPE_COLORS)
# multiplicador atacante -> defensor (tabela padrão, igual no Champions)
_SE = {"Fire": "Grass Ice Bug Steel", "Water": "Fire Ground Rock", "Electric": "Water Flying", "Grass": "Water Ground Rock",
       "Ice": "Grass Ground Flying Dragon", "Fighting": "Normal Ice Rock Dark Steel", "Poison": "Grass Fairy",
       "Ground": "Fire Electric Poison Rock Steel", "Flying": "Grass Fighting Bug", "Psychic": "Fighting Poison",
       "Bug": "Grass Psychic Dark", "Rock": "Fire Ice Flying Bug", "Ghost": "Psychic Ghost", "Dragon": "Dragon",
       "Dark": "Psychic Ghost", "Steel": "Ice Rock Fairy", "Fairy": "Fighting Dragon Dark"}
_NVE = {"Normal": "Rock Steel", "Fire": "Fire Water Rock Dragon", "Water": "Water Grass Dragon",
        "Electric": "Electric Grass Dragon", "Grass": "Fire Grass Poison Flying Bug Dragon Steel",
        "Ice": "Fire Water Ice Steel", "Fighting": "Poison Flying Psychic Bug Fairy", "Poison": "Poison Ground Rock Ghost",
        "Ground": "Grass Bug", "Flying": "Electric Rock Steel", "Psychic": "Psychic Steel",
        "Bug": "Fire Fighting Poison Flying Ghost Steel Fairy", "Rock": "Fighting Ground Steel", "Ghost": "Dark",
        "Dragon": "Steel", "Dark": "Fighting Dark Fairy", "Steel": "Fire Water Electric Steel", "Fairy": "Fire Poison Steel"}
_IMM = {"Normal": "Ghost", "Electric": "Ground", "Fighting": "Ghost", "Poison": "Steel", "Ground": "Flying",
        "Psychic": "Dark", "Ghost": "Normal", "Dragon": "Fairy"}
IMMUNE_ABIL = {"Levitate": "Ground", "Flash Fire": "Fire", "Water Absorb": "Water", "Storm Drain": "Water",
               "Volt Absorb": "Electric", "Lightning Rod": "Electric", "Motor Drive": "Electric", "Sap Sipper": "Grass",
               "Earth Eater": "Ground", "Well-Baked Body": "Fire", "Dry Skin": "Water", "Eelevate": "Ground"}


def mult(atk, defs):
    m = 1.0
    for d in defs:
        if d in _IMM.get(atk, "").split():
            m *= 0
        elif d in _SE.get(atk, "").split():
            m *= 2
        elif d in _NVE.get(atk, "").split():
            m *= 0.5
    return m


NATURES = {"Lonely": ("atk", "def"), "Brave": ("atk", "spe"), "Adamant": ("atk", "spa"), "Naughty": ("atk", "spd"),
           "Bold": ("def", "atk"), "Relaxed": ("def", "spe"), "Impish": ("def", "spa"), "Lax": ("def", "spd"),
           "Timid": ("spe", "atk"), "Hasty": ("spe", "def"), "Jolly": ("spe", "spa"), "Naive": ("spe", "spd"),
           "Modest": ("spa", "atk"), "Mild": ("spa", "def"), "Quiet": ("spa", "spe"), "Rash": ("spa", "spd"),
           "Calm": ("spd", "atk"), "Gentle": ("spd", "def"), "Sassy": ("spd", "spe"), "Careful": ("spd", "spa")}
STATS = ["hp", "atk", "def", "spa", "spd", "spe"]
STAT_PT = {"hp": "PV", "atk": "Atq", "def": "Def", "spa": "AtqEsp", "spd": "DefEsp", "spe": "Vel"}
STAT_EN = {"hp": "HP", "atk": "Atk", "def": "Def", "spa": "SpA", "spd": "SpD", "spe": "Spe"}


def calc_stats(base, sp, nature):
    plus, minus = NATURES.get(nature, (None, None))
    out = {}
    for s in STATS:
        if s == "hp":
            out[s] = base[s] + 75 + sp[s]
        else:
            v = base[s] + 20 + sp[s]
            m = 1.1 if s == plus else 0.9 if s == minus else 1.0
            out[s] = int(v * m)
    return out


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


# ------------------------------------------------------------------ calculadora
def rodar_calcs(time):
    calcs = time.get("calculos", [])
    if not calcs:
        return []
    entrada = {"calculos": [c["entrada"] for c in calcs]}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(entrada, f, ensure_ascii=False)
        tmp = f.name
    r = subprocess.run(["node", os.path.join(ROOT, "calc", "calc.js"), "dano", tmp], capture_output=True, text=True,
                       encoding="utf-8")
    os.unlink(tmp)
    if r.returncode != 0:
        raise Erro("A calculadora recusou um cálculo:\n" + (r.stderr or r.stdout))
    res = json.loads(r.stdout)
    for c, x in zip(calcs, res):
        c["_res"] = x
    return calcs


def rodar_velocidades(nomes):
    if not nomes:
        return []
    r = subprocess.run(["node", os.path.join(ROOT, "calc", "calc.js"), "velocidade", ", ".join(nomes)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise Erro("Erro na faixa de velocidade:\n" + (r.stderr or r.stdout))
    return json.loads(r.stdout)


# ------------------------------------------------------------------ sprites
def sprite_id(name):
    parts = name.split("-")
    if len(parts) == 1:
        return tid(name)
    return tid(parts[0]) + "-" + tid("".join(parts[1:]))


def sprite(name, base_name):
    os.makedirs(CACHE, exist_ok=True)
    for cand in dict.fromkeys([sprite_id(name), sprite_id(base_name), tid(base_name)]):
        path = os.path.join(CACHE, cand + ".png")
        if os.path.exists(path) and os.path.getsize(path) > 100:
            return path, cand == sprite_id(name)
        for folder in ("home-centered", "dex", "gen5"):
            url = f"https://play.pokemonshowdown.com/sprites/{folder}/{cand}.png"
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "pokemon-champions-teams"})
                data = urllib.request.urlopen(req, timeout=15).read()
                if len(data) > 100:
                    open(path, "wb").write(data)
                    return path, cand == sprite_id(name)
            except Exception:
                continue
    return None, False


# ------------------------------------------------------------------ estilos
AZUL = colors.HexColor("#1F3A68")
AZUL_CLARO = colors.HexColor("#E8EEF8")
CINZA = colors.HexColor("#5B6472")
DESTAQUE = colors.HexColor("#F2B705")

ss = {
    "capa_t": ParagraphStyle("capa_t", fontName=FONT_B, fontSize=30, leading=36, textColor=AZUL, alignment=TA_CENTER),
    "capa_s": ParagraphStyle("capa_s", fontName=FONT, fontSize=13, leading=18, textColor=CINZA, alignment=TA_CENTER),
    "h1": ParagraphStyle("h1", fontName=FONT_B, fontSize=18, leading=23, textColor=AZUL, spaceBefore=10, spaceAfter=8, keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName=FONT_B, fontSize=13.5, leading=18, textColor=AZUL, spaceBefore=8, spaceAfter=4, keepWithNext=1),
    "p": ParagraphStyle("p", fontName=FONT, fontSize=10.5, leading=15, spaceAfter=5),
    "pequeno": ParagraphStyle("pequeno", fontName=FONT, fontSize=8.5, leading=11.5, textColor=CINZA),
    "cel": ParagraphStyle("cel", fontName=FONT, fontSize=9, leading=12),
    "cel_b": ParagraphStyle("cel_b", fontName=FONT_B, fontSize=9, leading=12, textColor=colors.white),
    "dica": ParagraphStyle("dica", fontName=FONT, fontSize=10, leading=14, backColor=colors.HexColor("#FFF6D6"),
                           borderColor=DESTAQUE, borderWidth=0.8, borderPadding=6, spaceBefore=4, spaceAfter=8),
    "mono": ParagraphStyle("mono", fontName="Courier", fontSize=8.5, leading=11),
}


def P(t, st="p"):
    return Paragraph(t, ss[st])


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def md(t):
    """**negrito** e *itálico* simples."""
    t = esc(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<i>\1</i>", t)
    return t


def paras(texto, st="p"):
    if isinstance(texto, list):
        return [P(md(x), st) for x in texto]
    return [P(md(x), st) for x in str(texto).split("\n\n") if x.strip()]


def tipo_badges(types, w=46, h=13):
    d = Drawing(len(types) * (w + 4), h)
    for i, t in enumerate(types):
        d.add(Rect(i * (w + 4), 0, w, h, rx=4, ry=4, fillColor=colors.HexColor(TYPE_COLORS[t]), strokeColor=None))
        d.add(String(i * (w + 4) + w / 2, 3.2, TYPE_PT[t], fontName=FONT_B, fontSize=7.5, fillColor=colors.white,
                     textAnchor="middle"))
    return d


def barras_stats(base, final, sp, w=230):
    h = 6 * 13
    d = Drawing(w, h)
    for i, s in enumerate(STATS):
        y = h - (i + 1) * 13 + 2
        d.add(String(0, y + 1, STAT_PT[s], fontName=FONT_B, fontSize=7.5))
        frac = min(final[s] / 260, 1)
        cor = "#E74C3C" if final[s] < 90 else "#F39C12" if final[s] < 130 else "#27AE60" if final[s] < 180 else "#1E8449"
        d.add(Rect(42, y, (w - 110) * frac, 9, fillColor=colors.HexColor(cor), strokeColor=None))
        d.add(String(w - 64, y + 1, f"{final[s]}", fontName=FONT_B, fontSize=7.5))
        d.add(String(w - 40, y + 1, f"({sp[s]} SP)" if sp[s] else "", fontName=FONT, fontSize=7, fillColor=CINZA))
    return d


def grafico_velocidade(linhas, w=480):
    # linhas: [(rotulo, valor, é_do_time)]
    linhas = sorted(linhas, key=lambda x: -x[1])
    h = len(linhas) * 14 + 4
    d = Drawing(w, h)
    mx = max(v for _, v, _ in linhas) or 1
    for i, (rot, v, meu) in enumerate(linhas):
        y = h - (i + 1) * 14
        d.add(String(0, y + 2, rot[:34], fontName=FONT_B if meu else FONT, fontSize=7.5))
        d.add(Rect(170, y, (w - 210) * v / mx, 10, fillColor=AZUL if meu else colors.HexColor("#B8C2D1"),
                   strokeColor=None))
        d.add(String(170 + (w - 210) * v / mx + 4, y + 2, str(v), fontName=FONT_B, fontSize=7.5))
    return d


KO_PT = [
    (r"guaranteed OHKO", "nocaute garantido com 1 golpe"),
    (r"([\d.]+)% chance to OHKO", r"\1% de chance de nocaute com 1 golpe"),
    (r"guaranteed (\d)HKO", r"nocaute garantido com \1 golpes"),
    (r"([\d.]+)% chance to (\d)HKO", r"\1% de chance de nocaute com \2 golpes"),
    (r"possible (\d)HKO", r"pode precisar de \1 golpes"),
    (r"after Leftovers recovery", "(contando a recuperação do Leftovers)"),
    (r"after Grassy Terrain recovery", "(contando a cura do Grassy Terrain)"),
    (r"after ([A-Za-z ]+?) recovery", r"(contando a recuperação de \1)"),
]


def ko_pt(t):
    for a, b in KO_PT:
        t = re.sub(a, b, t)
    return t


def barra_dano(lo, hi, w=300, h=16, lado="defesa"):
    d = Drawing(w, h + 10)
    d.add(Rect(0, 8, w, h, fillColor=colors.HexColor("#E9EDF3"), strokeColor=colors.HexColor("#C9D2E0")))
    x0, x1 = w * min(lo, 100) / 100, w * min(hi, 100) / 100
    if lado == "ataque":
        cor = "#27AE60" if lo >= 100 else "#E67E22" if hi >= 100 else "#8E99A8"
    else:
        cor = "#27AE60" if hi < 100 else "#C0392B" if lo >= 100 else "#E67E22"
    d.add(Rect(0, 8, x0, h, fillColor=colors.HexColor(cor), strokeColor=None))
    d.add(Rect(x0, 8, max(x1 - x0, 1), h, fillColor=colors.HexColor(cor), fillOpacity=0.45, strokeColor=None))
    d.add(String(w / 2, 12.5, f"{lo:.1f}% – {hi:.1f}% da vida", fontName=FONT_B, fontSize=8.5, textAnchor="middle"))
    for pct in (25, 50, 75):
        d.add(String(w * pct / 100, 0, f"{pct}%", fontName=FONT, fontSize=6, fillColor=CINZA, textAnchor="middle"))
    return d


def veredito(lo, hi, lado="defesa"):
    """lado="defesa": o defensor é do seu time (verde = aguenta).
    lado="ataque": o atacante é do seu time (verde = nocauteia)."""
    verde, laranja, vermelho, cinza = "#1E8449", "#D35400", "#C0392B", "#5B6472"
    if lado == "ataque":
        if lo >= 100:
            return f'<font color="{verde}"><b>✔ NOCAUTEIA SEMPRE</b></font>'
        if hi >= 100:
            return f'<font color="{laranja}"><b>⚠ PODE NOCAUTEAR</b></font>'
        return f'<font color="{cinza}"><b>✘ NÃO NOCAUTEIA DE UMA VEZ</b></font>'
    if hi < 100:
        return f'<font color="{verde}"><b>✔ AGUENTA</b></font>'
    if lo >= 100:
        return f'<font color="{vermelho}"><b>✘ CAI DE UMA VEZ</b></font>'
    return f'<font color="{laranja}"><b>⚠ PODE CAIR</b></font>'


def lado_do_calc(entrada, nomes_time):
    a = tid(entrada["atacante"]["species"])
    d = tid(entrada["defensor"]["species"])
    em_time = lambda x: any(x == n or x.startswith(n) for n in nomes_time)
    if em_time(a) and not em_time(d):
        return "ataque"
    return "defesa"


def tabela(cab, linhas, larg, cor=AZUL):
    data = [[P(esc(c), "cel_b") for c in cab]] + [[P(md(x), "cel") for x in l] for l in linhas]
    t = Table(data, colWidths=larg, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), cor),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, AZUL_CLARO]),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#C9D2E0")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ]))
    return t


# ------------------------------------------------------------------ PDF
def gerar(time, saida):
    validar(time)
    calcs = rodar_calcs(time)
    pokes = time["pokemon"]
    W = A4[0] - 30 * mm
    story = []

    # ---------- capa
    story += [Spacer(1, 30 * mm), P(esc(time["nome"]), "capa_t"), Spacer(1, 4 * mm),
              P(f"{esc(time.get('tipo', ''))} · Pokémon Champions · Reg {META['regulation']}", "capa_s"),
              Spacer(1, 2 * mm),
              P(f"Arquétipo: {esc(time.get('arquetipo', ''))} · Dificuldade: {esc(time.get('dificuldade', ''))}", "capa_s"),
              Spacer(1, 12 * mm)]
    celulas = []
    for p in pokes:
        img, _ = sprite(p["species"], p["_rec"]["name"])
        cel = [Image(img, 26 * mm, 26 * mm) if img else Spacer(1, 26 * mm),
               P(f"<b>{esc(p['species'])}</b>", "cel"), P(esc(p.get("item", "")), "pequeno")]
        celulas.append(cel)
    grade = [celulas[i:i + 3] for i in range(0, len(celulas), 3)]
    grade = [[Table([[x] for x in c], colWidths=[W / 3 - 4]) for c in linha] + [""] * (3 - len(linha)) for linha in grade]
    g = Table(grade, colWidths=[W / 3] * 3)
    g.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    story += [g, Spacer(1, 10 * mm),
              P(f"Gerado em {date.today().strftime('%d/%m/%Y')} · dados do Showdown (mod Champions) e calculadora "
                f"@smogon/calc em modo Champions · {len(calcs)} cálculos rodados na hora", "pequeno"),
              PageBreak()]

    # ---------- ideia
    story += [P("1. A ideia do time", "h1")] + paras(time["ideia"])
    if time.get("como_nasceu"):
        story += [P("Como o time nasceu", "h2")] + paras(time["como_nasceu"])
    if time.get("como_vence"):
        story += [P("Como ele ganha uma partida", "h2")] + paras(time["como_vence"])
    if time.get("resumo_rapido"):
        story += [P("<b>Resumo em uma frase:</b> " + md(time["resumo_rapido"]), "dica")]

    # ---------- pokémon
    story += [PageBreak(), P("2. Os 6 Pokémon, um por um", "h1")]
    for p in pokes:
        rec, form = p["_rec"], p["_form"]
        sp = p["_sp"]
        final = calc_stats(form["base_stats"], sp, p["nature"])
        img, exato = sprite(p["species"], rec["name"])
        topo_txt = [P(f"<font size=15><b>{esc(p['species'])}</b></font> @ {esc(p.get('item', '—'))}", "p"),
                    tipo_badges(form["types"]),
                    Spacer(1, 3),
                    P(f"<b>Habilidade:</b> {esc(p.get('ability', ''))} · <b>Natureza:</b> {esc(p['nature'])}"
                      f" · <b>SP:</b> {esc(p['sp'])}", "cel"),
                    P(f"<b>Golpes:</b> {esc(' · '.join(p['moves']))}", "cel"),
                    P(f"<b>Função:</b> {md(p.get('funcao', ''))}", "cel")]
        topo = Table([[Image(img, 30 * mm, 30 * mm) if img else "", topo_txt, barras_stats(form["base_stats"], final, sp)]],
                     colWidths=[33 * mm, W - 33 * mm - 85 * mm, 85 * mm])
        topo.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("BACKGROUND", (0, 0), (-1, -1), AZUL_CLARO),
                                  ("BOX", (0, 0), (-1, -1), 0.6, AZUL)]))
        bloco = [topo, Spacer(1, 4)]
        mega = ITEMS.get(tid(p.get("item", "")), {}).get("mega_stone_for")
        if mega:
            mrec = [f for f in rec["forms"] if f["required_item"] and tid(f["required_item"]) == tid(p["item"])]
            mf = next((f for f in mrec if tid(f["name"]).startswith(tid(p["species"]))), mrec[0] if mrec else None)
            if mf:
                mfin = calc_stats(mf["base_stats"], sp, p["nature"])
                bloco.append(P(f"<b>Como Mega ({esc(mf['name'])}):</b> {' / '.join(TYPE_PT[t] for t in mf['types'])} · "
                               f"{', '.join(a['name'] for a in mf['abilities'])} · "
                               + " / ".join(f"{STAT_PT[s]} {mfin[s]}" for s in STATS), "cel"))
        gtab = [[f"**{m}**", MOVES[tid(m)]["type"] and TYPE_PT[MOVES[tid(m)]["type"]],
                 {"Physical": "Físico", "Special": "Especial", "Status": "Status"}[MOVES[tid(m)]["category"]],
                 str(MOVES[tid(m)]["power"] or "—"), str(MOVES[tid(m)]["accuracy"]),
                 p.get("golpes_explicacao", {}).get(m, "")] for m in p["moves"]]
        bloco.append(tabela(["Golpe", "Tipo", "Cat.", "Poder", "Prec.", "Para que serve"], gtab,
                            [27 * mm, 17 * mm, 17 * mm, 15 * mm, 14 * mm, W - 90 * mm]))
        for rot, chave in (("Por que esse item", "item_motivo"), ("Por que esse spread", "spread_motivo"),
                           ("Dicas de uso", "dicas")):
            if p.get(chave):
                bloco += [P(f"<b>{rot}:</b> " + md(p[chave]), "p")]
        story += [KeepTogether(bloco[:3]), *bloco[3:], Spacer(1, 8)]

    # ---------- paste
    story += [PageBreak(), P("3. Paste para o Showdown", "h1"),
              P("Copie e cole no Showdown, na calculadora ou no team builder. No formato Champions, o campo EVs guarda os SP.", "p")]
    linhas = []
    for p in pokes:
        sp = p["_sp"]
        evs = " / ".join(f"{sp[s]} {STAT_EN[s]}" for s in STATS if sp[s])
        linhas += [f"{p['species']} @ {p.get('item', '')}", f"Ability: {p.get('ability', '')}", "Level: 50",
                   f"EVs: {evs}", f"{p['nature']} Nature"] + [f"- {m}" for m in p["moves"]] + [""]
    story.append(Table([[P("<br/>".join(esc(x) for x in linhas), "mono")]], colWidths=[W],
                       style=[("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F4F6F9")),
                              ("BOX", (0, 0), (-1, -1), 0.5, CINZA)]))

    # ---------- montagem
    if time.get("montagem"):
        story += [P("4. Como montar no jogo", "h1"),
                  tabela(["Pokémon", "O que fazer no Champions", "Custo aprox. (VP)"],
                         [[m.get("pokemon", ""), m.get("passos", ""), m.get("custo", "")] for m in time["montagem"]],
                         [32 * mm, W - 62 * mm, 30 * mm])]

    # ---------- velocidade
    story += [P("5. Ordem de velocidade", "h1"),
              P("Barras azuis = seu time. Barras cinza = velocidade máxima (natureza +, 32 SP) das ameaças do meta.", "pequeno")]
    linhas_v = []
    for p in pokes:
        final = calc_stats(p["_form"]["base_stats"], p["_sp"], p["nature"])
        v = final["spe"]
        if tid(p.get("item", "")) == "choicescarf":
            v = int(v * 1.5)
        linhas_v.append((p["species"] + (" (Scarf)" if tid(p.get("item", "")) == "choicescarf" else ""), v, True))
        mega = ITEMS.get(tid(p.get("item", "")), {}).get("mega_stone_for")
        if mega:
            for f in p["_rec"]["forms"]:
                if f["required_item"] and tid(f["required_item"]) == tid(p["item"]) and \
                        tid(f["name"]).startswith(tid(p["species"])):
                    linhas_v.append((f["name"], calc_stats(f["base_stats"], p["_sp"], p["nature"])["spe"], True))
    refs = rodar_velocidades(time.get("velocidade_referencias", []))
    for r in refs:
        linhas_v.append((r["pokemon"].split(" (")[0] + " (máx.)", r["natureza +, 32 SP (máximo)"], False))
    story.append(grafico_velocidade(linhas_v, W))
    if time.get("velocidade_texto"):
        story += paras(time["velocidade_texto"])

    # ---------- aberturas
    if time.get("aberturas"):
        story += [P("6. Aberturas (leads)", "h1"),
                  tabela(["Abertura", "No banco", "Turno 1", "Turno 2", "Quando usar"],
                         [[a.get("dupla", ""), a.get("banco", ""), a.get("turno1", ""), a.get("turno2", ""),
                           a.get("quando", "")] for a in time["aberturas"]],
                         [30 * mm, 26 * mm, (W - 86 * mm) / 2, (W - 86 * mm) / 2, 30 * mm])]

    # ---------- matriz de decisão do turno 1
    mz = time.get("matriz_turno1")
    if mz:
        bloco = [P("Matriz de decisão do turno 1", "h2"),
                 P(f"<b>Abertura:</b> {md(mz.get('abertura', ''))}. Em Doubles os dois lados escolhem ao mesmo tempo: "
                   "nenhuma jogada é a certa sempre. Veja o que acontece em cada cruzamento e varie para não ficar previsível.", "p")]
        planos = mz["planos"]
        respostas = mz["respostas"]
        cab = ["Seu plano"] + [f"Se o adversário: {r}" for r in respostas]
        linhas_m = []
        for i, pl in enumerate(planos):
            linhas_m.append([f"**{pl['nome']}**: {pl.get('acao', '')}"] + [mz["resultados"][i][j] for j in range(len(respostas))])
        larg_r = (W - 50 * mm) / max(1, len(respostas))
        bloco.append(tabela(cab, linhas_m, [50 * mm] + [larg_r] * len(respostas)))
        if mz.get("como_misturar"):
            bloco.append(P("<b>Como variar:</b> " + md(mz["como_misturar"]), "dica"))
        story += [KeepTogether(bloco)]

    # ---------- exemplos de partida
    if time.get("exemplos"):
        story += [PageBreak(), P("7. Exemplos de partida, turno a turno", "h1"),
                  P("Situações reais explicadas passo a passo para você reconhecer na hora de jogar.", "pequeno")]
        for ex in time["exemplos"]:
            bloco = [P(md(ex["titulo"]), "h2")]
            if ex.get("situacao"):
                bloco.append(P("<b>Situação:</b> " + md(ex["situacao"]), "p"))
            for i, t in enumerate(ex.get("turnos", []), 1):
                bloco.append(P(f"<b>Turno {i}.</b> " + md(t), "p"))
            if ex.get("licao"):
                bloco.append(P("<b>Lição:</b> " + md(ex["licao"]), "dica"))
            story += [KeepTogether(bloco)]

    # ---------- prévia
    if time.get("previa"):
        story += [P("8. Prévia do time: quem levar", "h1"),
                  tabela(["Adversário tem...", "Leve estes 4", "Comece com"],
                         [[x.get("adversario", ""), x.get("leve", ""), x.get("abertura", "")] for x in time["previa"]],
                         [50 * mm, W - 100 * mm, 50 * mm])]

    # ---------- matchups
    if time.get("matchups"):
        story += [P("9. Contra as ameaças do meta", "h1"),
                  tabela(["Ameaça", "Por que é perigosa", "Como jogar"],
                         [[m.get("ameaca", ""), m.get("perigo", ""), m.get("como", "")] for m in time["matchups"]],
                         [32 * mm, (W - 32 * mm) / 2, (W - 32 * mm) / 2])]

    # ---------- respostas aos núcleos do meta
    if time.get("respostas_nucleos"):
        story += [P("Contra os núcleos do meta", "h1"),
                  P("Uso não é vitória: os números vêm das fontes citadas e a resposta usa a calculadora do projeto.", "pequeno"),
                  tabela(["Núcleo ou lead", "Uso / vitória", "Como o seu time responde"],
                         [[f"**{r.get('nucleo', '')}**",
                           " · ".join(x for x in (f"uso {r['uso']}%" if r.get("uso") else "",
                                                  f"vitória {r['vitoria']}%" if r.get("vitoria") else "",
                                                  r.get("fonte", "")) if x),
                           r.get("resposta", "")] for r in time["respostas_nucleos"]],
                         [38 * mm, 34 * mm, W - 72 * mm])]

    # ---------- cálculos
    if calcs:
        story += [PageBreak(), P("10. Cálculos de dano (calculadora, modo Champions)", "h1"),
                  P("Todos rodados agora pela calculadora do projeto. Quando um número depende de alguma condição "
                    "(Aurora Veil, boosts, clima, forma Mega...), o resultado sem ela aparece logo abaixo.", "pequeno")]
        nomes_time = {tid(p["species"]) for p in pokes} | {tid(p["_rec"]["name"]) for p in pokes}
        for c in calcs:
            x = c["_res"]
            lado = lado_do_calc(c["entrada"], nomes_time)
            lo, hi = x["porcentagem"]
            ko = re.search(r"--\s*(.*)$", x["resumo"])
            linhas_c = [P(f"<b>{md(c.get('titulo', ''))}</b> &nbsp; {veredito(lo, hi, lado)}", "p"),
                        barra_dano(lo, hi, lado=lado),
                        P(f"<b>Resultado:</b> {lo}–{hi}% da vida" + (f" · {esc(ko_pt(ko.group(1)))}" if ko else ""), "cel"),
                        P("<b>Condições:</b> " + esc("; ".join(x.get("condicoes", []))), "cel")]
            if x.get("sem_condicoes"):
                s0 = x["sem_condicoes"]
                k0 = re.search(r"--\s*(.*)$", s0["resumo"])
                linhas_c.append(P(f"<b>Sem essas condições:</b> {s0['porcentagem'][0]}–{s0['porcentagem'][1]}%"
                                  + (f" · {esc(ko_pt(k0.group(1)))}" if k0 else "") + " " + veredito(*s0["porcentagem"], lado), "cel"))
            if x.get("outra_forma_defensor"):
                o = x["outra_forma_defensor"]
                k1 = re.search(r"--\s*(.*)$", o["resumo"])
                linhas_c.append(P(f"<b>Contra {esc(o['forma'])}:</b> {o['porcentagem'][0]}–{o['porcentagem'][1]}%"
                                  + (f" · {esc(ko_pt(k1.group(1)))}" if k1 else "") + " " + veredito(*o["porcentagem"], lado), "cel"))
            if c.get("comentario"):
                linhas_c.append(P("<b>O que isso quer dizer:</b> " + md(c["comentario"]), "cel"))
            linhas_c.append(P("Linha do Showdown: " + esc(x["resumo"]), "pequeno"))
            story += [Table([[linhas_c]], colWidths=[W], style=[("BOX", (0, 0), (-1, -1), 0.4, CINZA),
                                                               ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAFBFD"))]),
                      Spacer(1, 5)]

    # ---------- fraquezas (automático)
    story += [PageBreak(), P("11. Fraquezas e resistências", "h1"),
              P("Calculado pelos tipos (Megas na forma normal). Habilidades que dão imunidade estão indicadas.", "pequeno")]
    lin = []
    for t in T:
        fracos, resist = [], []
        for p in pokes:
            ab = p.get("ability", "")
            m = 0 if IMMUNE_ABIL.get(ab) == t else mult(t, p["_form"]["types"])
            nm = p["species"] + (f" ({ab})" if IMMUNE_ABIL.get(ab) == t else "")
            if m > 1:
                fracos.append(f"{nm} {'4x' if m == 4 else '2x'}")
            elif m < 1:
                resist.append(f"{nm} {'imune' if m == 0 else '½' if m == 0.5 else '¼'}")
        alerta = "⚠ " if len(fracos) >= 3 or (len(fracos) >= 2 and not resist) else ""
        lin.append([f"{alerta}**{TYPE_PT[t]}**", ", ".join(fracos) or "—", ", ".join(resist) or "—"])
    story.append(tabela(["Tipo", "Fracos (dano dobrado)", "Resistem ou imunes"], lin, [26 * mm, (W - 26 * mm) / 2, (W - 26 * mm) / 2]))
    if time.get("fraquezas_estrategicas"):
        story += [P("O que derrota o plano de jogo", "h2")] + paras(time["fraquezas_estrategicas"])

    # ---------- vantagens / plano / erros
    if time.get("vantagens"):
        story += [P("12. Vantagens", "h1")] + [P("• " + md(v), "p") for v in time["vantagens"]]
    if time.get("plano"):
        pl = time["plano"]
        story += [P("13. Plano de jogo", "h1")]
        for rot, k in (("Início", "inicio"), ("Meio", "meio"), ("Fim", "fim")):
            if pl.get(k):
                story.append(P(f"<b>{rot}:</b> " + md(pl[k]), "p"))
    if time.get("erros_comuns"):
        story += [P("14. Erros comuns", "h1")] + [P("✗ " + md(e), "p") for e in time["erros_comuns"]]
    if time.get("ajustes"):
        story += [P("15. Ajustes possíveis", "h1")] + [P("→ " + md(a), "p") for a in time["ajustes"]]
    if time.get("historico"):
        story += [P("Histórico de mudanças", "h2")] + [P(md(h), "pequeno") for h in time["historico"]]

    def rodape(canvas, doc):
        canvas.saveState()
        canvas.setFont(FONT, 8)
        canvas.setFillColor(CINZA)
        canvas.drawString(15 * mm, 10 * mm, f"{time['nome']} · Pokémon Champions Reg {META['regulation']}")
        canvas.drawRightString(A4[0] - 15 * mm, 10 * mm, f"página {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(saida, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=15 * mm,
                            bottomMargin=18 * mm, title=time["nome"], author="Pokémon Champions — Times")
    doc.build(story, onFirstPage=rodape, onLaterPages=rodape)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    time = json.load(open(src, encoding="utf-8"))
    saida = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(src)[0] + ".pdf"
    try:
        gerar(time, saida)
    except Erro as e:
        print(str(e))
        sys.exit(1)
    print(f"PDF gerado: {saida}")


if __name__ == "__main__":
    main()
