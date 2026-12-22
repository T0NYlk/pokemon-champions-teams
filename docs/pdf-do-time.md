# PDF do time

Todo time finalizado vira um **PDF** bem explicado, com sprites, tipos coloridos, barras de atributos, gráfico de velocidade, tabelas, exemplos de partida e cálculos com veredito. O PDF é gerado por `scripts/gerar_pdf_time.py` a partir de um arquivo JSON com o conteúdo do time.

## Passo a passo (quando o time estiver 100% montado)

1. Escreva `times/<nome-do-time>.json` no formato abaixo (exemplo completo: `scripts/exemplos/time-exemplo.json`).
2. Gere o PDF direto na pasta do projeto, para ele aparecer na aba **Contexto**:
   ```
   pip install -q reportlab
   git pull
   python scripts/gerar_pdf_time.py times/<nome-do-time>.json "/mnt/project-files/<Nome do Time>.pdf"
   cp "/mnt/project-files/<Nome do Time>.pdf" times/<nome-do-time>.pdf
   ```
3. Se o gerador recusar (golpe que o Pokémon não aprende, item repetido, SP inválido, cálculo inválido), **corrija o time** e gere de novo. Nunca contorne a validação.
4. Atualize `times/README.md`, faça commit (`time: <nome>`) com o `.json` e o `.pdf` e dê push.
5. Rode `python scripts/paste_time.py times/<nome-do-time>.json` e mande o paste completo e o aberto na resposta.
6. Anexe o PDF (em `post_message`, use `attached_outputs` com `kind: "file"` e o caminho em `/mnt/project-files`) e diga que ele está na aba Contexto.
7. Se o time mudar depois, edite o mesmo JSON, acrescente uma linha em `historico` e gere o PDF de novo **com o mesmo nome** (substitui o antigo).

## O que escrever (qualidade)

O PDF é para alguém ler e entender o time **sem ter visto a conversa**. Então:
- Português simples e direto. Explique termos na primeira vez (ex.: "Fake Out (golpe com prioridade que impede o alvo de agir no turno 1)").
- Cada campo de texto responde "o quê" e "por quê". Nada de "bom golpe": diga contra quem e quando usar.
- **Exemplos são obrigatórios:** pelo menos 2 em `exemplos`, cada um com uma situação real (o que o adversário trouxe), 2 a 4 turnos explicados e uma lição.
- Todos os números de dano vêm de `calculos`, que o gerador roda na calculadora. Em cada cálculo, escreva o `comentario` explicando em uma frase o que o número significa para o jogo.
- Spreads justificados com as metas do otimizador (`node calc/calc.js spread`).
- Antes de fechar os spreads, rode `node calc/calc.js meta` (defesa e ataque) para cada Pokémon: os grupos OHKO/2HKO contra os ~70 mais usados entram na seção de matchups, e as metas sugeridas alimentam o `spread` (bulk primeiro).
- A matriz de decisão do turno 1 (`matriz_turno1`) é obrigatória: sem probabilidades inventadas, descreva o resultado de cada cruzamento.

## Formato do JSON

| Campo | Obrigatório | Conteúdo |
|---|---|---|
| `nome` | sim | Nome do time |
| `tipo` | sim | Campeão / Criativo / Meme / Anti-meta... |
| `arquetipo`, `dificuldade` | sim | Ex.: "Commander + Aurora Veil", "Média" |
| `resumo_rapido` | sim | O plano em uma frase |
| `secoes_extra` | não | Seções a mais depois do resumo: lista de `{"titulo", "paragrafos", "tabela": {"cabecalho", "linhas"}}`, por exemplo "Por que este time serve para o torneio X" |
| `secoes_extra` para torneio | sim, em time novo | Duas seções: "MD3 com lista aberta" (tabela jogo 1/2/3, surpresa que vale revelada, matchups ruins) e "O que testar antes do torneio". Veja as seções 14 e 15 de `apresentacao-de-time.md` |
| `ideia` | sim | Lista de parágrafos: o plano e por que funciona no meta |
| `como_nasceu`, `como_vence` | sim | Parágrafos |
| `pokemon` | sim | 6 objetos (abaixo) |
| `montagem` | sim | `[{pokemon, passos, custo}]`: o que fazer no jogo e custo em VP |
| `velocidade_referencias` | sim | Nomes das ameaças para o gráfico de velocidade |
| `velocidade_texto` | não | Comentário sobre a ordem de velocidade |
| `aberturas` | sim | `[{dupla, banco, turno1, turno2, quando}]`, mínimo 3 |
| `matriz_turno1` | sim | `{abertura, planos: [{nome, acao}], respostas: [...], resultados: [[texto por resposta] por plano], como_misturar}`: o que acontece em cada cruzamento plano x resposta do adversário e quando alternar |
| `respostas_nucleos` | sim | `[{nucleo, uso, vitoria, fonte, resposta}]`: como o time responde a cada núcleo/lead de `meta/nucleos.json` (ao menos as `prioridade_de_resposta`); `resposta` cita quem, qual golpe e o número de `node calc/calc.js nucleos` |
| `exemplos` | sim | `[{titulo, situacao, turnos: [...], licao}]`, mínimo 2 |
| `previa` | sim | `[{adversario, leve, abertura}]` |
| `matchups` | sim | `[{ameaca, perigo, como}]`, as ~6–8 maiores ameaças |
| `calculos` | sim | `[{titulo, entrada: <JSON do comando dano>, comentario}]`, 5–10 cálculos |
| `fraquezas_estrategicas` | sim | O que derrota o plano de jogo |
| `vantagens`, `erros_comuns`, `ajustes` | sim | Listas |
| `plano` | sim | `{inicio, meio, fim}` |
| `historico` | não | Lista de mudanças com data |

Cada Pokémon:

```json
{"species": "Ninetales-Alola", "item": "Light Clay", "ability": "Snow Warning", "nature": "Timid",
 "sp": "32/0/0/8/0/26", "moves": ["Aurora Veil", "Blizzard", "Moonblast", "Protect"],
 "funcao": "...", "golpes_explicacao": {"Aurora Veil": "...", "Blizzard": "...", "Moonblast": "...", "Protect": "..."},
 "item_motivo": "...", "spread_motivo": "...", "dicas": "..."}
```

Pokémon que Mega Evolui: use a forma normal em `species` e a Mega Stone em `item`. O PDF mostra os atributos da Mega sozinho.

Texto aceita `**negrito**` e `*itálico*`.
