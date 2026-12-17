# Calculadora de dano e otimizador de spread (Champions)

Motor: **@smogon/calc** ([smogon/damage-calc](https://github.com/smogon/damage-calc)) em modo Champions, o mesmo da calculadora do Showdown e do Pikalytics. Ele é compilado e testado pelo GitHub Actions toda segunda-feira (`calc/vendor/`). Para usar, basta ter Node.js: não há nada para instalar.

```
node calc/calc.js dano   '<json>'      # ou caminho de um arquivo .json
node calc/calc.js spread '<json>'
node calc/calc.js stats  '<json>'
node calc/calc.js velocidade "Incineroar, Primarina"   # faixa de velocidade, forma normal e Mega
node calc/calc.js checar "Incineroar: Knock Off, Fake Out"   # aprende? (várias: separe com ;)
node calc/calc.js checar time.txt                          # time colado do Showdown/PokéSynergy
node calc/calc.js respostas Rillaboom                      # quem do meta vence a ameaça no 1x1
node calc/test.js                      # testes
```

## Como escrever um Pokémon (set)

```json
{"species": "Incineroar", "item": "Sitrus Berry", "ability": "Intimidate",
 "nature": "Careful", "sp": "32/0/2/0/32/0",
 "boosts": {"atk": -1}, "status": "psn", "hpPercent": 100}
```

- `sp`: `PV/Atq/Def/AtqEsp/DefEsp/Vel`, máximo 32 por atributo e 66 no total.
- **Mega:** use o nome da forma Mega (`"Charizard-Mega-Y"`, `"Dragonite-Mega"`, `"Heatran-Mega"`), e a habilidade da Mega é aplicada.
- `boosts`: estágios (ex.: Intimidate recebido = `{"atk": -1}`; Commander = `+2` em tudo).
- `status`: `psn`, `tox`, `brn`, `par`, `slp`, `frz`.
- Nomes em inglês, como no Showdown.

## Campo

```json
{"weather": "sol|chuva|areia|neve", "terrain": "grassy|psychic|electric|misty",
 "attackerSide": {"helpingHand": true, "tailwind": true},
 "defenderSide": {"reflect": true, "lightScreen": true, "auroraVeil": true, "friendGuard": true},
 "singles": false}
```

O padrão é Doubles: golpes em área já levam a redução de 0,75x.

## `checar`: o Pokémon aprende o golpe? O set vale na regulação?

```
node calc/calc.js checar "Incineroar: Knock Off, Fake Out; Floette-Mega: Moonblast"
node calc/calc.js checar '{"species": "Incineroar", "ability": "Intimidate", "item": "Sitrus Berry", "golpes": ["Fake Out"]}'
```

Responde em poucas linhas, sem precisar ler a ficha inteira em `data/pokemon/`: `"aprende"` ou `"NÃO aprende"` para cada golpe, e `avisos` se a habilidade não é do Pokémon, se o item não existe na regulação ou se o Pokémon não é legal. Use antes de citar qualquer golpe.

Também aceita o **time exportado do Showdown ou do PokéSynergy** (o texto com `@ Item`, `Ability:`, `EVs:` e `- golpe`), colado entre aspas ou salvo num arquivo `.txt`. Além do learnset, ele avisa:
- valores que parecem **EV de Scarlet/Violet** (252/508): no Champions são SP, máx. 32 por atributo e 66 no total;
- **Item Clause** e **Species Clause** (item ou espécie repetida no time).

Os comandos `dano` e `spread` fazem a mesma checagem: se o set for ilegal, a saída traz `avisos` e o `texto_para_o_time` começa com **⚠️ SET ILEGAL**. O cálculo sai mesmo assim (para contas hipotéticas), mas **nunca** use esse número num time.

## `respostas`: quem vence uma ameaça do meta?

```
node calc/calc.js respostas Rillaboom
node calc/calc.js respostas '{"ameaca": "Regidrago", "quantos": 5, "campo": {"weather": "Rain"}}'
```

Usa o set do meta da ameaça (`meta/meta-sets.json`) e testa cada set do meta contra ela: o melhor golpe de cada lado, quem age primeiro e se ganha o 1x1 de dano. Devolve as `respostas` (até 10) e quem pressiona mas perde o 1x1 (`pressionam_mas_perdem_o_1x1`). Só conta dano e velocidade (sem Protect, Fake Out, Intimidate ou parceiro): serve para achar candidatos a counter, que depois você confere com `dano`. Para uma ameaça que não está no meta, passe o set em `"set"`.

## `dano`

```json
{"atacante": {set}, "defensor": {set}, "golpe": "Facade", "campo": {campo}}
```

O golpe pode ser `{"name": "Draco Meteor", "crit": true, "hits": 3}`. Para vários cálculos de uma vez, use `{"calculos": [ {...}, {...} ]}`.

Além do resumo, a saída traz:
- `condicoes`: tudo de que o número depende (forma normal ou **Mega**, itens, Doubles, clima, terreno, Veil, telas, Helping Hand, boosts, status, crítico);
- `sem_condicoes`: o mesmo cálculo **sem** as condições situacionais (Veil, telas, boosts, clima, terreno...), sempre que houver alguma;
- `outra_forma_defensor`: o mesmo cálculo contra a **outra forma** do defensor (normal se ele é Mega, Mega se ele é normal);
- `texto_para_o_time`: uma frase pronta com o número, as condições e as variações. **Use essa frase no time e no documento.**

Habilidades de entrada da própria Mega (ex.: Special Order da Mega Tatsugiri, +1 AtqEsp) já são aplicadas pelo motor; **não** some de novo em `boosts`. Intimidate recebido precisa ser posto em `boosts` (`{"atk": -1}`).

O resumo vem no formato do Showdown (formato: `<SP e habilidade do atacante> <golpe> vs. <SP do defensor>: <dano mín.>-<dano máx.> (<% mín.> - <% máx.>) -- <chance de KO>`), o dano mínimo e máximo, a porcentagem e as 16 rolagens.

## `spread`: achar o **mínimo** de SP que cumpre os objetivos

```json
{
  "pokemon": {"species": "Incineroar", "item": "Sitrus Berry", "ability": "Intimidate"},
  "naturezas": ["Careful", "Impish", "Adamant"],
  "metas": [
    {"tipo": "aguentar", "atacante": {set}, "golpe": "Close Combat", "campo": {}, "golpes": 1},
    {"tipo": "passar", "pokemon": {set}, "mod": "tailwind"},
    {"tipo": "passar", "velocidade": 120},
    {"tipo": "ficar_abaixo", "velocidade": 60},
    {"tipo": "nocautear", "defensor": {set}, "golpe": "Flare Blitz", "golpes": 2, "chance_min": 1}
  ],
  "minimo": "0/0/0/0/0/0",
  "sobra_em": ["atk", "hp"]
}
```

- **aguentar:** nenhuma rolagem do golpe nocauteia (`"golpes": 2` = aguenta dois). `"permitir_rolagens": 1` aceita até 1 das 16 rolagens nocauteando.
- **passar:** fica mais rápido que uma velocidade ou que um set. `mod` no alvo: `tailwind`, `scarf`, `+1`, `-1`, `electroweb`, `icywind`, `paralisia`. `meu_mod` aplica o mesmo no seu Pokémon. Choice Scarf no item já é considerado.
- **ficar_abaixo:** para Trick Room.
- **nocautear:** `chance_min` 1 = garantido; 0.5 = pelo menos 8 das 16 rolagens.
- **sobra_em:** onde colocar os SP que sobrarem, em ordem.

A saída traz, para cada natureza: se é possível, o spread final, o mínimo exigido pelas metas, os SP que sobraram, os atributos finais e a checagem de cada meta com o spread completo.

## `meta`: contra os ~70 mais usados de uma vez

```json
{"modo": "defesa", "pokemon": {set}, "top": 70, "campo": {}}
{"modo": "ataque", "pokemon": {set}, "golpe": "Earth Power", "top": 70}
```

Usa `meta/meta-sets.json` (set mais comum de cada Pokémon do meta, gerado todo mês, mais os sets **assumidos** de Pokémon novos em `meta/meta-sets-extra.json`). Agrupa em OHKO garantido / OHKO possível / 2HKO garantido / 2HKO possível / 3HKO / 4HKO+ / imune.
- **defesa:** para cada ameaça, o golpe dela que mais machuca o seu Pokémon. `metas_sugeridas_para_spread` traz, prontas para o `spread`, as metas `aguentar` dos golpes que ele quase aguenta.
- **ataque:** quem o seu golpe derruba. `metas_sugeridas_para_spread` traz metas `nocautear` dos alvos que ficam perto do OHKO.

**Bulk primeiro:** monte o spread começando pelas metas de sobrevivência sugeridas; Velocidade só com alvo concreto; o resto em ataque.

## `nucleos`: o seu time contra os núcleos e leads do meta

```json
{"time": [ {set com "golpes": [..]}, ... ], "campo": {}}
```

Lê `meta/nucleos.json`. Para cada membro de cada núcleo/lead: quem do seu time mais o derruba (resposta) e quem ele derruba do seu time. Também lista quem fica **sem OHKO garantido**. Só compara dano.

## Regras para não errar

1. Use **somente** `node calc/calc.js`. Não instale `@smogon/calc` do npm nem use outra calculadora: a versão do npm não tem a M-D nem todas as mudanças do Champions.
2. Toda afirmação de dano no time vem do `texto_para_o_time` (com as condições). Nunca escreva "aguenta X" sem dizer em quais condições, e diga também o que acontece sem elas.
3. Pokémon que pode Mega Evoluir: deixe claro se o número é da forma normal ou da Mega.
4. Velocidade de adversários: use `velocidade` e cite a faixa (ex.: Incineroar 112 neutro / 123 máximo), não um número só.

**Regra do projeto:** antes de sugerir um spread, rode o `spread` com metas reais do meta atual (`meta/uso-showdown.md` traz os spreads mais usados de cada ameaça). Só use 32/32/2 quando os números mostrarem que é o melhor.
