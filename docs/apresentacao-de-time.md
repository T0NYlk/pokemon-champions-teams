# Modelo de apresentação de time

Todo time entregue segue este modelo, na ordem abaixo. A inspiração é o que o CybertronVGC faz antes da gameplay (o time inteiro explicado, Pokémon por Pokémon, com leads e plano de jogo) e os team reports do Wolfe Glick (como o time nasceu e cálculos que justificam cada spread). Escreva para quem vai jogar com o time amanhã: concreto, sem enrolação, com números.

Regras de conteúdo:
- **Todo golpe, habilidade e item foi conferido** em `data/pokemon/<nome>.md` e `data/items.md`. Nunca escreva "confira no jogo".
- **Todo número de velocidade é calculado** pela fórmula do Champions (`docs/regras-e-mecanicas.md`) e comparado com o meta real (`meta/uso-showdown.md`, `meta/meta-atual.md`).
- **Cálculos de dano e spreads** saem da calculadora do repositório (`node calc/calc.js dano|spread`, ver `calc/README.md`). Todo spread vem do otimizador, com as metas declaradas; nunca 32/32/2 por padrão. Se não der para rodar código, marque como "estimativa".
- Item Clause e Species Clause verificados antes de entregar.

---

## 0. Cabeçalho

```
# Time "<Nome do time>" — <Tipo de pedido: Campeão / Criativo / Meme / ...> — Reg <X>
Arquétipo: <ex.: Tailwind + Sol, Trick Room, Commander, Balance com Fake Out>
Dificuldade: <Fácil / Média / Alta> · Mega: <Pokémon> (e Mega alternativa, se houver)
```

Abaixo, uma linha com os 6 Pokémon e seus itens (o "banner" do vídeo).

## 1. A ideia do time (o "pitch")

3 a 6 frases: qual é o plano de vitória, por que funciona **neste** meta e qual a surpresa. Responda:
- Como esse time ganha um jogo?
- O que o adversário vai ter dificuldade de fazer contra ele?
- Como o time nasceu (o Pokémon ou combo de partida, e por que cada peça entrou). Este é o ponto do Wolfe.

## 2. Os 6 Pokémon (um bloco para cada)

Para cada Pokémon:

```
### <Pokémon> @ <Item>
Habilidade: <habilidade> · Natureza: <natureza> · SP: <PV/Atq/Def/AtqEsp/DefEsp/Vel>
Atributos finais (nível 50): <PV> PV / <Atq> / <Def> / <AtqEsp> / <DefEsp> / <Vel>
Golpes: <1>, <2>, <3>, <4>
```

Depois:
- **Função no time:** em uma frase.
- **Por que cada golpe:** um item por golpe: alvo principal e situação de uso.
- **Por que o item:** e qual seria a alternativa.
- **Por que esse spread:** as metas que o otimizador cumpriu, com os números da calculadora. Ex.: "25 SP de Vel. = 170, passa Garchomp Jolly (169)"; "18 PV / 16 Def aguentam Close Combat de Sneasler Adamant após Intimidate (76,6–90,4%) e Heat Wave de Mega Charizard Y no sol (30,3–36,2%)"; para onde foram os SP que sobraram e por quê.
- **Dicas de uso:** quando trocar, quando dar Protect, quando Mega Evoluir.

## 3. Paste para o Showdown

Bloco pronto para importar no Showdown, calculadora ou team builder. O Showdown usa SP no campo de EVs no formato Champions:

```
Zangoose @ Toxic Orb
Ability: Toxic Boost
Level: 50
EVs: 2 HP / 32 Atk / 32 Spe
Jolly Nature
- Fake Out
- Facade
- Close Combat
- Knock Off
```

Entregue **dois** pastes, gerados por `python scripts/paste_time.py times/<nome>.json` (com o time ainda em conversa, escreva os dois à mão):
- **Completo:** com os SP. É só do usuário, para importar e para a lista fechada dos juízes.
- **Aberto (open team sheet):** sem os SP. É o que o adversário vê: Pokémon, item, habilidade, natureza e golpes. É o que se cola no torneio de lista aberta.

**Código de importação no jogo:** só o jogo gera, depois que o usuário monta o time. Peça e registre; se ainda não existe, escreva "a gerar no jogo".

## 4. Checklist de montagem no jogo

Tabela com o que o jogador precisa fazer no Champions: habilidade oculta a trocar, naturezas, golpes a ensinar, itens a comprar e custo aproximado em VP.

## 5. Ordem de velocidade

Tabela do time do mais rápido ao mais lento, com a velocidade final e o que cada um passa ou perde no meta. Depois, as mesmas velocidades sob o controle de velocidade do time (Tailwind ×2, Icy Wind/Electroweb ×2/3, Trick Room invertido).

## 6. Aberturas (leads)

| Abertura | No banco | Turno 1 | Turno 2 | Quando usar |
|---|---|---|---|---|

Pelo menos 3 aberturas: a principal, uma alternativa e uma contra o arquétipo que mais incomoda o time.

### Matriz de decisão do turno 1

Para a abertura principal: 2 planos seus x 2 ou 3 respostas do adversário (ex.: atacar, Protect, Fake Out em quem), com o resultado de cada cruzamento e uma regra de quando usar cada plano. Objetivo: não ficar previsível (ideia de equilíbrio de Nash, usada pela IA do Wisp Coach).

## 7. Prévia do time: quem levar

| Tipo de adversário | Leve estes 4 | Abertura |
|---|---|---|

Cubra no mínimo: ofensivo padrão, Trick Room, Tailwind, Commander, chuva, sol, times com muitas Fadas e o espelho do arquétipo. **Chuva, sol, Trick Room e Tailwind** levam também uma frase de plano: o que fazer no turno 1 e quem fecha o jogo.

## 8. Matchups contra o meta

Para cada um dos ~8 Pokémon ou núcleos mais usados (de `meta/uso-showdown.md` e `meta/meta-atual.md`): por que é perigoso, como jogar contra e quem do time responde.

## 9. Cálculos-chave

5 a 10 cálculos rodados com `node calc/calc.js dano`, copiando o resumo do Showdown que ele devolve. Ex.: "Facade com Toxic Boost do Zangoose vs Incineroar 32 PV / 32 Def". Inclua os golpes que o time mais teme e os KOs que ele precisa garantir.

## 10. Fraquezas do time

| Tipo | Quem é fraco | Quem resiste ou é imune |
|---|---|---|

Depois, as 2 ou 3 fraquezas **estratégicas** (não só tipo): o que derrota o plano de jogo (ex.: Haze contra Commander, Taunt contra Trick Room, Fake Out no Pokémon com Focus Sash).

## 11. Vantagens

Lista curta do que o time faz melhor que os times comuns.

## 12. Plano de jogo

1. **Início:** o que precisa acontecer nos turnos 1 e 2.
2. **Meio:** como manter o controle (troca, Intimidate, recolocar Tailwind, quando Mega Evoluir).
3. **Fim:** quem fecha a partida e o que guardar para o final.

## 13. Erros comuns e ajustes

- 3 a 5 erros que um jogador novo com o time cometeria.
- Trocas possíveis: "se você enfrenta muito X, troque Y por Z" (sempre com golpes já conferidos).

## 14. MD3 com open team sheet

Obrigatória em todo time, mesmo para MD1.

| | O que o adversário já sabe | Seu lead e plano | O que muda se ele se adaptar |
|---|---|---|---|
| **Jogo 1** | A lista (sem SP) | Lead principal | |
| **Jogo 2** | Seu lead, seus 4 e seu ritmo | Depois de vencer / depois de perder | |
| **Jogo 3** | Tudo, menos os SP | A linha mais segura | |

- **Surpresa que funciona revelada:** diga qual é e por que continua boa com a lista na mão do adversário (ele precisa gastar turno, mudar o lead ou deixar alguém no banco). Se só funciona escondida (Scarf inesperado, Illusion que a lista entrega), não é o plano do time.
- **O que ainda fica escondido:** SP e velocidade exata. Diga qual número pega o adversário de surpresa.
- **Matchups ruins assumidos:** 1 a 3, com o plano de menor dano e quando aceitar a derrota do jogo 1 para guardar informação.

## 15. O que testar antes do torneio

Lista curta (3 a 5), em ordem de prioridade: a matchup ou decisão, como testar e o resultado que faz mudar o time.

No PDF, as seções 14 e 15 entram em `secoes_extra`.

---

## Quando usar este modelo

- **Durante a montagem** (propostas, ajustes, dúvidas): responda na conversa, de forma enxuta (seções 0, 1, 2 resumida, 3, 6, 7, 10, 14 e 15, as quatro últimas em poucas linhas), sem criar documento.
- **Quando o time estiver 100% montado** (o usuário confirmou a versão final): gere o **PDF** do time com todas as seções acima, seguindo `docs/pdf-do-time.md` (JSON + `scripts/gerar_pdf_time.py`, salvo em `/mnt/project-files` para aparecer na aba Contexto).
- **Se o time mudar depois:** edite o mesmo JSON, anote em `historico` e gere o PDF de novo com o mesmo nome.
