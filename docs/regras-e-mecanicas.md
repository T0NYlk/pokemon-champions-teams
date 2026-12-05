# Regras do formato e mecânicas do Champions

Valores de golpes e habilidades alterados: `data/champions-changes.md` (gerado do código, sempre atual).

## Formato ranked Doubles (VGC)

| Regra | Detalhe |
|---|---|
| Batalha | Doubles. Leva 6, escolhe 4 na prévia (team preview de 90 s). |
| Nível | Todos ajustados para 50. |
| Species Clause | Não repete espécie. Formas regionais e Megas contam como a mesma espécie (Tatsugiri e Mega Tatsugiri = 1 vaga). |
| Item Clause | Cada item só uma vez no time. Duas Mega Stones diferentes podem estar no time. |
| Mega Evolução | Só uma por batalha. É ativada manualmente no turno. Acontece no início do turno, antes dos golpes, e a nova velocidade já vale naquele turno. Não se desfaz se o Pokémon desmaiar. |
| Terastal / Dynamax / Z | Não existem. |
| Lendários | Sem Míticos nem Lendários restritos. Sub-lendários entram quando a regulação libera (M-D: Regis, Latis, Heatran, Swords of Justice). |
| Tempo | 20 min de partida, 7 min de "Your Time", 45 s por turno. |
| Ranked | Ninguém vê o time aberto (sem Open Team Sheet). O adversário só vê espécies na prévia, não golpes, itens ou spreads. |

## Stat Points (SP) e fórmula de atributos

- **66 SP no total, no máximo 32 por atributo.** 1 SP = +1 no atributo no nível 50 (equivale a 8 EVs).
- **IVs sempre 31.** Não dá para zerar IV de Velocidade: para ficar lento, use natureza que reduz Velocidade e 0 SP.
- **Fórmulas (nível 50):**
  - PV = base + 75 + SP
  - Outros = (base + 20 + SP) × natureza (1,1 / 1,0 / 0,9, arredondando para baixo)
- Exemplo: Garchomp (Vel. base 102), Jolly com 32 SP → (102 + 20 + 32) × 1,1 = **169**.
- **Spreads comuns:** 32/32 em dois atributos + 2 no terceiro (= 66). Formato de escrita no projeto: `PV/Atq/Def/AtqEsp/DefEsp/Vel`, ex.: `2/32/0/0/0/32`.

## Custos no jogo (VP)

Valores de guias da comunidade, não oficiais:

| Ação | Custo |
|---|---|
| Maximizar um atributo (32 SP) | 160 VP (5 VP por SP; os 66 SP saem 330 VP) |
| Mudar natureza (Stat Alignment) | 500 VP |
| Trocar para habilidade oculta | 500 VP |
| Trocar um golpe | 250 VP |
| Mega Stone | 2.000 VP |
| Itens premium (Scope Lens, Light Ball, Mental Herb, Rocky Helmet) | 1.000 VP |
| Itens de tipo, Shell Bell | 700 VP |
| Berries | 400 VP |

Training Tickets zeram custos de treino. O tutorial de Mega dá 8 pedras: Beedrillite, Gyaradosite, Garchompite, Steelixite, Heracronite, Aggronite, Manectite e Abomasite.

## Mecânicas que mudam em relação a Scarlet/Violet

Confirmadas no código do Showdown (mod `champions`):

- **PP:** escala própria, no máximo 20. Golpes de 5 PP → 8; 10 → 12; 15 → 16; 20 ou mais → 20.
- **Paralisia:** 1/8 de chance de perder o turno (em SV era 1/4). Velocidade cai pela metade normalmente.
- **Sono:** dura 2 ou 3 turnos (chance de 1/3 de acordar no 2º turno).
- **Congelamento:** no máximo 3 turnos, com 1/4 de chance de descongelar a cada turno.
- **Commander (Dondozo + Tatsugiri):**
  - Golpes mirados no Tatsugiri que está dentro do Dondozo são redirecionados para outro alvo (na prática, o Dondozo).
  - Golpes em área ignoram o Tatsugiri antes do cálculo, então o Dondozo leva o dano **sem a redução de área (0,75x)**.
  - Order Up não dá boost se o Tatsugiri já desmaiou.
- **Toxic Boost:** 2x nos golpes físicos (em SV era 1,5x).
- **Unseen Fist e Piercing Drill:** golpes de contato passam pelo Protect, mas causam só 1/4 do dano.
- **Flash Fire:** o bônus de Fogo fica permanente, mesmo depois de Mega Evoluir.
- **Stalwart:** ignora redirecionamento (Follow Me, Rage Powder, Storm Drain, Lightning Rod) e Substitute.
- **Healer:** 50% por turno (era 30%).
- **Trick Room:** sem o "underflow" de velocidade.
- **Golpes com poder ou precisão diferentes:** tabela completa em `data/champions-changes.md`. Exemplos: Rock Slide 95% e 20% de flinch, Bone Rush 30, Beak Blast 120, Snipe Shot 85, Apple Acid 90, Crush Claw, Dragon Claw e Shadow Claw contam como cortantes (Sharpness).

## Golpes e habilidades que costumam gerar erro

Antes de afirmar, sempre consulte `data/pokemon/<nome>.md`. Exemplos de golpes que **não existem** para esses Pokémon no Champions:

- Incineroar: **sem** Knock Off e U-turn (tem Fake Out, Parting Shot, Darkest Lariat, Throat Chop).
- Garchomp: sem Nasty Plot.
- Dragonite e Gengar: sem Encore.
- Archaludon: sem Body Press, Mirror Coat e Metal Burst.
- Heatran: sem Eruption (tem Body Press, Earth Power, Flash Cannon).
- Lucario: sem Follow Me.
- Umbreon: sem Knock Off.
- Gliscor: tem Tailwind e Knock Off, mas **não** tem Taunt.

## Ausentes do Champions

Não estão no jogo: Amoonguss, Gothitelle, Nidoking, Nidoqueen e Weezing (entre outros). Lista completa do que **está** no jogo: `data/pokemon-index.md`.
