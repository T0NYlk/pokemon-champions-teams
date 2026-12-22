# Pokémon Champions: base para montar times (instruções para o Claude)

Para montar ou explicar times, siga `INSTRUCOES-DO-PROJETO.md` (as mesmas regras do Projeto no claude.ai).

## Regras obrigatórias de cálculo

- Dano, spreads e velocidades: **somente** `node calc/calc.js` (manual em `calc/README.md`). **Nunca** instale `@smogon/calc` do npm nem use outra calculadora ou as mecânicas de Scarlet/Violet.
- Toda afirmação de dano usa o `texto_para_o_time` que a calculadora devolve: número **com as condições** (Veil, telas, boosts, clima, terreno, Helping Hand, forma normal ou Mega) e o resultado **sem** elas quando existirem.
- Velocidade de adversário é sempre uma faixa (`node calc/calc.js velocidade "Nome"`), nunca um número único.

## Torneios e entrega de time

- Antes de falar de qualquer torneio, leia `torneios/ficha.md` e preencha a `torneios/matriz.md`. Obrigatório que falha reprova; o que não está na página é "não confirmado" e não é recomendado. Nunca inscreva nem pague nada pelo usuário.
- Todo time é pensado para MD3 com open team sheet e sai com os dois pastes (`python scripts/paste_time.py times/<nome>.json`). Regras completas: seção *Torneios* de `INSTRUCOES-DO-PROJETO.md`.

## Estrutura

- `data/`: **gerado**, não edite à mão. Vem de `scripts/build_data.py`, que lê os arquivos do Pokémon Showdown (`data/` e `data/mods/champions/`) como texto, sem executar código.
- `meta/uso-showdown.md`: **gerado** por `scripts/build_meta.py` a partir de smogon.com/stats (mensal).
- `meta/meta-atual.md`, `meta/patches.md`: escritos à mão (pelo Claude), revisados todo mês.
- `meta/torneios-limitless.md`: **gerado** por `python scripts/meta_limitless.py --desde AAAA-MM-DD --ate AAAA-MM-DD --top 30 > meta/torneios-limitless.md` (uso e vitória em torneios online MD3 com 33+ jogadores).
- `torneios/`: ficha do usuário (filtros, alvos, sites, descartados), matriz de avaliação e plano até o próximo torneio. Escrito à mão.
- `times/`: times finalizados: `<nome>.json` (conteúdo) e `<nome>.pdf` (gerado por `scripts/gerar_pdf_time.py`, ver `docs/pdf-do-time.md`). O PDF também vai para `/mnt/project-files` (aba Contexto do Projeto). Índice em `times/README.md`.
- `calc/`: calculadora (`node calc/calc.js dano|spread|stats|velocidade|meta|nucleos|checar|respostas`, manual em `calc/README.md`). `calc/vendor/` é **gerado** pelo workflow `calculadora.yml` (motor @smogon/calc compilado); não edite.
- `docs/`: regras, mecânicas, modelo de apresentação, tipos de pedido, fundamentos.
- `.github/workflows/atualizar-dados.yml`: toda segunda-feira (e manualmente) baixa o Showdown, regenera `data/` e `meta/uso-showdown.md` e faz commit se algo mudou; depois reconfere todos os times (`scripts/validar_time.py`) e falha, com aviso por e-mail, se algum deixou de valer.

## Rodar localmente

```
bash scripts/baixar_showdown.sh /tmp/ps        # baixa só os arquivos de dados
python scripts/build_data.py /tmp/ps data "$(cat /tmp/ps/COMMIT)"
python scripts/build_meta.py data/json/meta.json meta
```

## Revisão mensal do meta (tarefa agendada)

Esta seção é a única lista de passos da revisão mensal: a tarefa agendada só aponta para cá.

1. Leia `data/json/meta.json` (regulação atual), `meta/meta-atual.md`, `meta/patches.md`, `meta/uso-showdown.md`, `meta/nucleos.json` e `meta/meta-sets-extra.json`. Rode `git log --since='35 days ago' --stat -- data meta` para ver o que a atualização de segunda mudou (golpes, Pokémon, itens novos ou alterados).
2. Pesquise na web: notas de patch oficiais e o Serebii (serebii.net/pokemonchampions/patch.shtml); se há regulação nova anunciada ou começando; uso, vitória, tier list e melhores aberturas no Pikalytics (pikalytics.com); times campeões recentes (Pikalytics, Victory Road); o ranking e os times evoluídos da IA do Wisp Coach (wispcoach.com/pt/meta e /pt/meta/evolved, só a parte gratuita, sem criar conta); o guia da Oakalytics (oakalytics.com/guides) para núcleos com uso e vitória. Trate o Wisp como uma opinião a mais: ele treina contra si mesmo e diverge dos humanos (ex.: Rillaboom).
   Rode também `scripts/meta_limitless.py` para as duas últimas semanas, regenere `meta/torneios-limitless.md` e confira em `torneios/ficha.md` se há data nova de Global Challenge, regional ou VR Challenge.
3. Atualize `meta/patches.md` com as versões novas (data, versão, o que mudou), sem apagar o histórico.
4. Reescreva `meta/meta-atual.md` mantendo a estrutura (inclusive a seção do Wisp Coach): data da revisão no topo, situação da regulação, tabela de uso e vitória com fonte e data, melhores aberturas, times campeões, leitura do meta (o que subiu ou caiu e por quê), mecânicas que mudaram e o que acompanhar. Se a regulação mudou e o Showdown ainda não atualizou `data/`, registre um aviso claro e não invente dados.
5. Reescreva `meta/nucleos.json` (núcleos, leads, vitória, amostra, fonte, data e `prioridade_de_resposta`). As instruções do Projeto leem a lista de prioridades daqui.
6. Revise `meta/meta-sets-extra.json`: sets assumidos de Pokémon que ainda não aparecem na estatística mensal (ajuste pelos sets mais vistos no Pikalytics e no Wisp; remova os que já entraram nos dados reais). Depois rode `python scripts/build_meta.py data/json/meta.json meta`.
7. Precisão: confira todo golpe, habilidade e item citado com `node calc/calc.js checar "Pokémon: golpe, golpe; Outro: golpe"` (mais rápido que ler as fichas) e as mudanças em `data/champions-changes.md`. Nunca invente números; cite fonte e data.
8. Não edite `data/` nem `meta/uso-showdown.md` (são gerados). Rode `node calc/test.js` e `python scripts/validar_time.py` antes do commit.
9. Faça commit em `main` com a mensagem `meta: revisão mensal AAAA-MM` e `git push`. Se nada relevante mudou, atualize mesmo assim a data da revisão e escreva um resumo curto.
