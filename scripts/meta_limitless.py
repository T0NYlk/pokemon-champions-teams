"""Uso e vitória dos Pokémon em torneios online do Limitless (Doubles, MD3).

Lê a API pública play.limitlesstcg.com/api. Só usa a biblioteca padrão.
Serve para estudar o que aparece nos torneios antes de um regional; NÃO serve para
aprovar torneio (Discord, custo e prêmio só estão na página de cada um).

Uso:
  python scripts/meta_limitless.py --desde 2026-12-15 --ate 2026-12-21
  python scripts/meta_limitless.py --desde 2026-12-15 --ate 2026-12-21 --time "Froslass, Regieleki, Primarina"
  opções: --min 33 (jogadores), --top 25, --cache <pasta>
As datas são em UTC. Torneios com regra própria (monotype, banlist...) ficam de fora pelo nome.
"""
import argparse
import collections
import concurrent.futures
import itertools
import json
import os
import re
import sys
import time
import urllib.request

API = "https://play.limitlesstcg.com/api/tournaments"
REGRA_PROPRIA = re.compile(
    r"monotype|banlist|underdog|off meta|rivalry|no reg|\buu\b|regulation u|dynamax|draft|archetype|theorybuilding|singles|new rules", re.I)


def baixar(url, cache, nome):
    caminho = os.path.join(cache, nome) if cache else None
    if caminho and os.path.exists(caminho):
        return json.load(open(caminho, encoding="utf-8"))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for tentativa in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                dados = json.load(r)
            break
        except OSError:
            if tentativa == 2:
                raise
            time.sleep(3 * (tentativa + 1))
    if caminho:
        json.dump(dados, open(caminho, "w", encoding="utf-8"))
    time.sleep(0.4)
    return dados


def listar(desde):
    achados = []
    for pagina in range(1, 40):
        lote = baixar(f"{API}?game=VGC&limit=50&page={pagina}", None, "")
        achados += lote
        if not lote or min(t["date"][:10] for t in lote) < desde:
            return achados
    sys.exit("Período longo demais: não cheguei à data inicial. Use um intervalo menor.")


def pct(v, d):
    return f"{100 * v / (v + d):.1f}%" if v + d else "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", required=True)
    ap.add_argument("--ate", required=True)
    ap.add_argument("--min", type=int, default=33)
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--time", default="", help="espécies separadas por vírgula: mostra quem usou todas")
    ap.add_argument("--cache", default="")
    a = ap.parse_args()
    if a.cache:
        os.makedirs(a.cache, exist_ok=True)

    torneios, listas, fora, alvos = [], [], [], {}
    for t in listar(a.desde):
        if not a.desde <= t["date"][:10] <= a.ate or t["players"] < a.min:
            continue
        if REGRA_PROPRIA.search(t["name"]):
            fora.append(f"{t['name']} (regra própria)")
        else:
            alvos[t["id"]] = t
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        detalhes = pool.map(lambda i: baixar(f"{API}/{i}/details", a.cache, i + "-d.json"), alvos)
        resultados = pool.map(lambda i: baixar(f"{API}/{i}/standings", a.cache, i + "-s.json"), alvos)
        dados = list(zip(alvos.values(), detalhes, resultados))
    for t, det, classificacao in dados:
        if not all(f.get("mode") == "BO3" for f in det["phases"]) or not det.get("decklists"):
            fora.append(f"{t['name']} (não é todo MD3 ou não publica listas)")
            continue
        n = 0
        for p in classificacao:
            deck, rec = p.get("decklist"), p.get("record") or {}
            if not isinstance(deck, list) or len(deck) != 6:
                continue
            n += 1
            listas.append({"torneio": t["name"], "id": t["id"], "data": t["date"][:10], "col": p.get("placing"), "de": t["players"],
                           "jogador": p["name"], "v": rec.get("wins", 0), "d": rec.get("losses", 0), "deck": deck})
        torneios.append((t, n))

    if not listas:
        sys.exit("Nenhuma lista encontrada com esses filtros.")
    print(f"# Limitless, {a.desde} a {a.ate} (UTC), MD3, {a.min}+ jogadores\n")
    media = pct(sum(l["v"] for l in listas), sum(l["d"] for l in listas))
    print(f"{len(torneios)} torneios, {len(listas)} listas, média geral de vitória {media} (compare com ela, não com 50%). Vitória = rodadas (MD3) dos jogadores que inscreveram o Pokémon, "
          "não só das partidas em que ele foi levado.\n")

    def tabela(titulo, chaves, minimo):
        uso, vit, der = collections.Counter(), collections.Counter(), collections.Counter()
        for l in listas:
            for k in chaves(l["deck"]):
                uso[k] += 1
                vit[k] += l["v"]
                der[k] += l["d"]
        print(f"\n## {titulo}\n\n| | Uso | Listas | Vitória |\n|---|---|---|---|")
        for k, n in uso.most_common(a.top):
            if n >= minimo:
                print(f"| {k} | {100 * n / len(listas):.1f}% | {n} | {pct(vit[k], der[k])} |")

    tabela("Pokémon", lambda d: sorted({p["name"] for p in d}), 1)
    tabela("Megas (pela Mega Stone)", lambda d: sorted({f"{p['name']} @ {p['item']}" for p in d
           if re.search(r"ite( [XYZ])?$", p.get("item") or "") and p["item"] != "Eviolite"}), 1)
    tabela("Duplas", lambda d: [" + ".join(x) for x in itertools.combinations(sorted({p["name"] for p in d}), 2)], 20)

    if a.time:
        alvo = {x.strip().lower() for x in a.time.split(",")}
        com = [l for l in listas if alvo <= {p["name"].lower() for p in l["deck"]}]
        print(f"\n## Quem usou {a.time}\n\n{len(com)} listas; vitória somada: {pct(sum(l['v'] for l in com), sum(l['d'] for l in com))}\n")
        for l in sorted(com, key=lambda l: -(l["v"] - l["d"]))[:12]:
            print(f"- {l['v']}-{l['d']}, {l['col'] or 'saiu'} de {l['de']}, {l['torneio']} ({l['data']}): "
                  + "; ".join(f"{p['name']} @ {p['item']} [{', '.join(p['attacks'])}]" for p in l["deck"]))

    print("\n## Torneios lidos\n")
    for t, n in torneios:
        print(f"- {t['date'][:10]}: [{t['name']}](https://play.limitlesstcg.com/tournament/{t['id']}/details), {t['players']} jogadores, {n} listas")
    if fora:
        print("\nDe fora: " + "; ".join(fora))


if __name__ == "__main__":
    main()
