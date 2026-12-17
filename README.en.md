# Pokémon Champions: a team-building base for ranked Doubles

*[Versão em português](README.md)*

A complete, always up-to-date database of **Pokémon Champions** (the current VGC / ranked Doubles regulation), built so an AI assistant like Claude can build and explain teams **without making things up**, like "Incineroar has Knock Off" (it doesn't, in Champions).

The explanations, team write-ups and instructions are in Brazilian Portuguese. Move, item, ability and Pokémon names are in English, as in the game and on Showdown.

## What's inside

| Folder / file | Contents | Updated |
|---|---|---|
| `data/pokemon/` | One file per legal Pokémon: types, stats, level 50 speeds, abilities, Megas, **every** move it learns (Champions power, accuracy and PP) and the Doubles moves it does **not** learn | Automatically, every Monday |
| `data/learnsets-compact.md` | Every move of every Pokémon, one line each | Automatically |
| `data/move-learners.md` | Who learns each move | Automatically |
| `data/moves.md`, `items.md`, `abilities.md` | Champions values and texts | Automatically |
| `data/champions-changes.md` | What works differently from Scarlet/Violet | Automatically |
| `data/speed-tiers.md` | Level 50 speed tiers | Automatically |
| `meta/uso-showdown.md` | Most used Pokémon, items, moves, spreads and partners on Showdown | Automatically, monthly |
| `meta/meta-atual.md`, `meta/nucleos.json`, `meta/patches.md` | Meta analysis, cores and patch history | Claude, monthly |
| `times/` | Finished teams with a full write-up and PDF | When a team is done |
| `calc/` | Damage calculator, spread optimizer and set checker, using the official Smogon/Showdown engine in Champions mode | Automatically, every Monday |

## Using it with Claude

1. Create a Project on claude.ai and paste `INSTRUCOES-DO-PROJETO.md` as its instructions (they are in Portuguese; you can ask Claude to answer in English).
2. The instructions tell Claude to read files straight from this repository, so the data is always current.
3. With code execution, Claude runs the calculator:

```
node calc/calc.js checar "Incineroar: Knock Off, Fake Out"
node calc/calc.js checar team.txt        # a team exported from Showdown or PokéSynergy
node calc/calc.js respostas Rillaboom    # which meta sets beat this threat 1v1
node calc/calc.js velocidade "Incineroar"
```

`checar` answers "does it learn this move here?" and `dano` and `spread` warn when a set is illegal. Full manual (Portuguese) in `calc/README.md`.

## Where the data comes from

- **Pokémon Showdown** (`champions` mod): learnsets, legality by regulation and Champions move and ability changes. Files are parsed as data; no Showdown code is executed.
- **Smogon usage stats** (smogon.com/stats): monthly usage.
- **Serebii, Pikalytics and official notes**: monthly meta review.

Every Monday a GitHub Actions workflow downloads Showdown, regenerates `data/`, commits if anything changed and re-checks every team in `times/`.

## License

Fan project, free and non-commercial. Code is under the [PolyForm Noncommercial 1.0.0](LICENSE) license and texts and teams under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): you can use, study and adapt it for personal use, with credit, but not sell it or use it in a paid product or service. `data/` comes from Pokémon Showdown and the calculator uses Smogon's engine, both MIT. Details in [NOTICE.md](NOTICE.md).

Pokémon is a trademark of Nintendo, Creatures Inc. and GAME FREAK inc. This project is not affiliated with them.
