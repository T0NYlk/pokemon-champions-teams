"""Gera os dois pastes de um time (JSON de times/): o completo, só seu, e o aberto (open team sheet).

O aberto tem o que o adversário vê: Pokémon, item, habilidade, natureza e golpes, sem SP.

Uso: python scripts/paste_time.py times/muralha-flamingo.json
"""
import json
import sys

STATS = ["HP", "Atk", "Def", "SpA", "SpD", "Spe"]


def paste(time, aberto):
    blocos = []
    for p in time["pokemon"]:
        linhas = [f"{p['species']} @ {p['item']}", f"Ability: {p['ability']}", "Level: 50"]
        if not aberto:
            sp = [int(x) for x in p["sp"].split("/")]
            linhas.append("EVs: " + " / ".join(f"{v} {s}" for v, s in zip(sp, STATS) if v))
        blocos.append("\n".join(linhas + [f"{p['nature']} Nature"] + [f"- {m}" for m in p["moves"]]))
    return "\n\n".join(blocos)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    t = json.load(open(sys.argv[1], encoding="utf-8"))
    print("=== COMPLETO (só seu; no Champions, o campo EVs guarda os SP) ===\n")
    print(paste(t, False))
    print("\n=== ABERTO (open team sheet: o que o adversário vê) ===\n")
    print(paste(t, True))
