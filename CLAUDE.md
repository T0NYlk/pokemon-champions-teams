# Pokémon Champions: base para montar times (instruções para o Claude)

Para montar ou explicar times, siga `INSTRUCOES-DO-PROJETO.md` (as mesmas regras do Projeto no claude.ai).

## Regras obrigatórias de cálculo

- Dano, spreads e velocidades: **somente** `node calc/calc.js` (manual em `calc/README.md`). **Nunca** instale `@smogon/calc` do npm nem use outra calculadora ou as mecânicas de Scarlet/Violet.
- Toda afirmação de dano usa o `texto_para_o_time` que a calculadora devolve: número **com as condições** (Veil, telas, boosts, clima, terreno, Helping Hand, forma normal ou Mega) e o resultado **sem** elas quando existirem.
- Velocidade de adversário é sempre uma faixa (`node calc/calc.js velocidade "Nome"`), nunca um número único.

## Estrutura

- `data/`: **gerado**, não edite à mão. Vem de `scripts/build_data.py`, que lê os arquivos do Pokémon Showdown (`data/` e `data/mods/champions/`) como texto, sem executar código.
- `meta/uso-showdown.md`: **gerado** por `scripts/build_meta.py` a partir de smogon.com/stats (mensal).
- `meta/meta-atual.md`, `meta/patches.md`: escritos à mão (pelo Claude), revisados todo mês.
- `times/`: times finalizados: `<nome>.json` (conteúdo) e `<nome>.pdf` (gerado por `scripts/gerar_pdf_time.py`, ver `docs/pdf-do-time.md`). O PDF também vai para `/mnt/project-files` (aba Contexto do Projeto). Índice em `times/README.md`.
- `calc/`: calculadora (`node calc/calc.js dano|spread|stats|velocidade|meta|nucleos`, manual em `calc/README.md`). `calc/vendor/` é **gerado** pelo workflow `calculadora.yml` (motor @smogon/calc compilado); não edite.
- `docs/`: regras, mecânicas, modelo de apresentação, tipos de pedido, fundamentos.
- `.github/workflows/atualizar-dados.yml`: toda segunda-feira (e manualmente) baixa o Showdown, regenera `data/` e `meta/uso-showdown.md` e faz commit se algo mudou.

## Rodar localmente

```
bash scripts/baixar_showdown.sh /tmp/ps        # baixa só os arquivos de dados
python scripts/build_data.py /tmp/ps data "$(cat /tmp/ps/COMMIT)"
python scripts/build_meta.py data/json/meta.json meta
```

## Revisão mensal do meta (tarefa agendada)

Quando executado como revisão mensal:
1. Leia `data/json/meta.json` (regulação atual) e `git log` das últimas semanas para ver o que o workflow mudou em `data/` (golpes, Pokémon, itens novos ou alterados).
2. Pesquise: notas de patch oficiais e o Serebii (serebii.net/pokemonchampions/patch.shtml), uso e tier list atual (Pikalytics, pikalytics.com), times campeões recentes (Pikalytics, Victory Road), o ranking e os times evoluídos da IA do Wisp Coach (wispcoach.com/pt/meta e /pt/meta/evolved; a parte gratuita), o guia da Oakalytics (oakalytics.com/guides) para núcleos com uso e vitória, e se há regulação nova anunciada. Trate o Wisp como uma opinião a mais: ele treina contra si mesmo e diverge dos humanos (ex.: Rillaboom).
3. Atualize `meta/patches.md` (novas versões) e reescreva `meta/meta-atual.md` com a data da revisão, os números atuais e o que mudou.
4. Se a regulação mudou e o Showdown ainda não atualizou, registre isso em `meta/meta-atual.md` como aviso e não invente dados.
5. Confira toda afirmação sobre golpes e habilidades contra `data/`.
6. Reescreva `meta/nucleos.json` (núcleos, leads, vitória, amostra, fonte, data e `prioridade_de_resposta`).
7. Revise `meta/meta-sets-extra.json`: sets assumidos de Pokémon que ainda não aparecem na estatística mensal (ajuste pelos sets mais vistos no Pikalytics/Wisp; remova os que já entraram nos dados reais).
8. Faça commit em `main` com a mensagem `meta: revisão mensal AAAA-MM`.
