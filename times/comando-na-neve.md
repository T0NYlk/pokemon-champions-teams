# Time "Comando na Neve" — Criativo — Reg M-D

**Arquétipo:** Commander (Dondozo + Tatsugiri) com Aurora Veil na neve e Fake Out
**Dificuldade:** Média · **Mega:** Tatsugiri (depois que o Dondozo cai) · **Mega alternativa:** Heatran
**Data:** 2026-12-05 · **Regulação:** M-D (02/12/2026 a 03/03/2027)

Dondozo @ Leftovers · Tatsugiri @ Tatsugirinite · Ninetales-Alola @ Light Clay · Heatran @ Heatranite · Rillaboom @ Assault Vest · Whimsicott @ Focus Sash

> **Como ler os números de dano.** Todos os cálculos abaixo vêm de `node calc/calc.js` (motor do Smogon em modo Champions, com a M-D). Cada um diz as condições em que vale (neve, Veil, forma Mega, boosts do Commander). Os spreads adversários são os mais usados da regulação anterior (`meta/uso-showdown.md`), porque a M-D ainda não tem um mês completo de estatísticas. Para Heatran, Regieleki e Regidrago (novos), usei 2/32/32 como suposição. Confira qualquer número na calculadora do Pikalytics.

---

## 1. A ideia do time (o "pitch")

O Dondozo com Commander ganha +2 em tudo e vira um tanque que também bate forte. O Tatsugiri fica protegido dentro dele, e o Dondozo +2 com Wave Crash derruba quase tudo em dois golpes. Esse plano tem três buracos conhecidos: Haze, Perish Song e golpes fortes de Grama e Elétrico. O resto do time existe para tapar esses buracos e para dar a você controle antes do Commander ligar.

**Como o time nasceu.** Você pediu Dondozo, Tatsugiri, Ninetales-Alola e Heatran. A Ninetales-Alola traz Snow Warning (habilidade oculta) e Aurora Veil por 8 turnos com Light Clay, então o Dondozo e o resto aguentam golpes sem precisar de Intimidate. O Heatran dá dano especial pesado e resiste a Fadas, Gelo e Dragão; ele é imune a Fogo (Flash Fire). Ele tem duas fraquezas sérias, Terra (4x) e Água (2x), e o Dondozo é Água, então o time precisava de alguém que resistisse a Terra e Água: o **Rillaboom** (Fake Out, Grassy Glide, terreno que enfraquece Earthquake). O sexto, o **Whimsicott**, cobre o que o Commander não aguenta: Taunt em Haze e Perish Song (com Prankster ele passa na frente), Encore, e Tailwind quando precisa. Sobre o Tailwind: você acha comum demais, e ele só entra porque o time é lento (Heatran 115, Rillaboom 105, Dondozo 57) e o Whimsicott é o único jeito de passar Regieleki, Sneasler e Mega Raichu Y. Se preferir, troque por Helping Hand (veja seção 13).

**Como o time ganha:** Veil + Fake Out nos turnos 1 e 2, Commander entra no meio, o Dondozo bate, e quando ele cai o Tatsugiri Mega Evolui e fecha.
**O que o adversário tem dificuldade de fazer:** matar o Tatsugiri (ele não pode ser atingido dentro do Dondozo) e matar o Dondozo +2 sem Haze, sem Perish Song e sem Grama ou Elétrico fortes.

---

## 2. Os 6 Pokémon

### Dondozo @ Leftovers
**Habilidade:** Oblivious · **Natureza:** Adamant · **SP:** 32/32/0/0/0/2
**Atributos (nível 50):** 257 PV / 167 Atq / 135 Def / 76 AtqEsp / 85 DefEsp / 57 Vel
**Golpes:** Order Up, Wave Crash, Earthquake, Protect

- **Função:** o tanque e o atacante principal. Com o Commander ele fica +2 em tudo (Vel 57 vira 114).
- **Golpes:**
  - *Order Up* (Dragão 80, 12 PP): com a Tatsugiri Droopy dentro dá +1 de Def. Não dá boost se o Tatsugiri já desmaiou.
  - *Wave Crash* (Água 120, 33% de recuo): o golpe principal. Com o Leftovers o recuo se paga.
  - *Earthquake* (Terra 100): acerta Heatran, Archaludon e Aço. **Ele atinge o aliado:** nunca use com o Heatran ao lado (4x de Terra). O Tatsugiri dentro dele não é atingido.
  - *Protect*: o turno 1 do Commander e para evitar Fake Out.
- **Item:** Leftovers cura 1/16 por turno. Alternativas: Sitrus Berry ou Chople Berry.
- **Spread:** 32/32/2: mais PV e Atq, o resto do que sobra em Vel. Testei trocar Atq por DefEsp (32/20/0/0/12/2 e 32/12/0/0/20/2). A mudança não altera quantos Thunderbolt do Regieleki ele aguenta (ele cai em dois golpes nos dois casos), mas faz o Wave Crash no Gholdengo cair de 69% para 25% de chance de matar e o 2HKO no Primarina cair de 85% para 18%. Por isso ficou 32/32/2.
- **Dicas:** O Oblivious ignora Intimidate e Taunt. O Haze zera o +2, então Primarina, Milotic e Froslass são os piores matchups (veja seção 8).

### Tatsugiri (Droopy) @ Tatsugirinite
**Habilidade:** Commander · **Natureza:** Timid · **SP:** 8/0/0/32/0/26
**Atributos:** forma normal 151 PV / 63 / 80 / 172 / 115 / 140 Vel · **Mega: 151 PV / 76 / 110 / 187 / 145 / 151 Vel** (Special Order: +1 AtqEsp ao Mega Evoluir)
**Golpes:** Draco Meteor, Muddy Water, Icy Wind, Protect

- **Função:** o Commander no começo, o fechador no final. A Mega Tatsugiri **não tem Commander**, então ela só Mega Evolui depois que o Dondozo cai.
- **Golpes:**
  - *Draco Meteor* (130, 90% de precisão, −2 AtqEsp): o dano de fim de jogo.
  - *Muddy Water* (90, 85% de precisão, área): pressiona os dois lados. **Tem 85%.** Se não gostar, troque por Dragon Pulse (85, 100%, um alvo).
  - *Icy Wind* (55, 95%): controle de velocidade em área sem Tailwind.
  - *Protect*.
- **Forma:** as três formas (Curly, Droopy, Stretchy) têm fichas idênticas na base. A única diferença é o efeito do Order Up do Dondozo: Curly dá +1 Atq, Droopy dá +1 Def, Stretchy dá +1 Vel. Escolhi Droopy porque o Dondozo +2 já bate forte e o ponto fraco dele é aguentar. No Pikalytics (05/12) a dupla com Droopy vence 51,9% contra 43,7% da Stretchy. Trocar de forma não custa nada.
- **Spread:** a Vel 151 da Mega passa Rillaboom e Archaludon com Vel máxima (150). Os 8 de PV deixam a Mega aguentar o Close Combat do Sneasler (82–97%, **só na forma Mega**; a forma normal leva OHKO, 112–133%).
- **Dicas:** o Tatsugiri dentro do Dondozo **não age, não troca e não pode Mega Evoluir**. Os dois ficam presos. Ele volta a agir quando o Dondozo desmaia.

### Ninetales-Alola @ Light Clay
**Habilidade:** Snow Warning (oculta) · **Natureza:** Timid · **SP:** 32/0/0/8/0/26
**Atributos:** 180 PV / 78 / 95 / 109 / 120 / 170 Vel
**Golpes:** Aurora Veil, Blizzard, Moonblast, Protect

- **Função:** liga a neve e o Aurora Veil (8 turnos com Light Clay). É o suporte do Commander.
- **Golpes:**
  - *Aurora Veil*: **só funciona na neve.** Se outro clima substituir a neve (sol do Mega Charizard Y, chuva do Pelipper), o Veil falha.
  - *Blizzard* (110, 70%, **não erra na neve**): mata Garchomp e Mega Salamence de um golpe. Fora da neve volta a 70%, e você não gosta de golpes imprecisos, então o Moonblast fica de reserva.
  - *Moonblast* (95, 100%): Dragões (Regidrago).
  - *Protect*.
- **Item:** Light Clay (Veil de 8 turnos). Alternativa: Focus Sash.
- **Spread:** 32 PV e Vel 170 (passa Garchomp 169 e Mega Charizard Y 167). Com a neve ela aguenta o Heat Wave do Heatran (74–88%) e o Dire Claw do Sneasler (71–84%).
- **Dicas:** **a neve é o que protege a Ninetales, não o Veil.** Sem a neve (clima trocado) o Dire Claw do Sneasler dá OHKO (107–127%) e o Heat Wave do Mega Charizard Y dá OHKO (128–151%). Com o Veil, o Dire Claw cai para 47–56%.

### Heatran @ Heatranite
**Habilidade:** Flash Fire · **Natureza:** Modest · **SP:** 16/0/0/32/0/18
**Atributos:** forma normal 182 PV / 99 / 126 / 200 / 126 / 115 Vel · **Mega: 182 PV / 126 / 126 / 249 / 161 / 105 Vel** (Water Compaction)
**Golpes:** Heat Wave, Earth Power, Flash Cannon, Protect

- **Função:** o atacante especial. É imune a Fogo.
- **Golpes:**
  - *Heat Wave* (95, 90%, área): derruba Rillaboom, Whimsicott e Kingambit.
  - *Earth Power* (90, 100%, um alvo): não atinge o aliado. Mata Heatran adversário e Regieleki de um golpe.
  - *Flash Cannon* (80, 100%): Fadas. Contra Mega Floette tira 60–71% (forma normal) ou 74–87% (Mega).
  - *Protect*.
- **Item:** Heatranite (Mega). Com o Mega o AtqEsp vai de 200 para 249, mas a Vel cai de 115 para 105.
- **Spread:** 16 PV, 32 AtqEsp e 18 Vel (115). Passa Incineroar e Primarina sem natureza de Velocidade (112), Kingambit com Vel máxima (112) e Heatran lento, **mas não passa Incineroar e Primarina com natureza de Velocidade (123)**. Aguenta o Hyper Voice do Primarina com Life Orb na forma normal (83–100%, só 6% de chance de morrer) e na Mega (66–79%).
- **Fraquezas:** o Earthquake do Garchomp com Life Orb no Grassy Terrain tem 75% de chance de matar (94–114%). Sem o terreno é OHKO garantido (191–226%).
- **Dicas:** o Water Compaction da Mega (+2 Def ao levar golpe de Água) não salva o Heatran de um Wave Crash de Basculegion (186–220%, OHKO). Não conte com ele.

### Rillaboom @ Assault Vest
**Habilidade:** Grassy Surge (oculta) · **Natureza:** Adamant · **SP:** 32/20/0/0/14/0
**Atributos:** 207 PV / 181 / 110 / 72 / 104 / 105 Vel
**Golpes:** Fake Out, Grassy Glide, High Horsepower, U-turn

- **Função:** controla o turno 1 com Fake Out, ativa o Grassy Terrain e traz o Tatsugiri com segurança.
- **Golpes:**
  - *Fake Out* (40, +3).
  - *Grassy Glide* (55, 100%, +1 no terreno): prioridade.
  - *High Horsepower* (95, 95%): mata Heatran (103–123%) e Regieleki (119–140%) de um golpe.
  - *U-turn* (70): troca e traz o Tatsugiri.
- **Item:** Assault Vest (1,5x DefEsp). Todos os golpes são ofensivos, então não atrapalha.
- **Spread:** 32 PV, 20 Atq e 14 DefEsp. O Heat Wave do Mega Charizard Y no sol (com o terreno) tem 19% de chance de matar (88–104%); com 32/32/0/0/2/0 eram 87,5%.
- **Fraqueza:** Incineroar (Flare Blitz mata, 108–129%) e Mega Charizard Y.

### Whimsicott @ Focus Sash
**Habilidade:** Prankster · **Natureza:** Timid · **SP:** 2/0/0/32/0/32
**Atributos:** 137 PV / 78 / 105 / 129 / 95 / 184 Vel
**Golpes:** Tailwind, Encore, Taunt, Moonblast

- **Função:** o plano B. Cobre Haze, Perish Song e Trick Room com Taunt e passa na frente por causa do Prankster (não funciona contra Sombrios).
- **Golpes:**
  - *Taunt*: impede Haze, Perish Song, Trick Room, Aurora Veil e Tailwind adversários.
  - *Encore*: prende o adversário em um golpe de status ou de Protect.
  - *Tailwind*: só quando a velocidade decidir (veja seção 5).
  - *Moonblast* (95, 100%): 62–74% no Regidrago e 72–85% no Garchomp.
- **Item:** Focus Sash. O Fake Out do Sneasler tira só 21–26% do Whimsicott (a Sash cobre o resto).
- **Spread:** o padrão 2/32/32 funciona melhor que 32 PV, porque com a Sash o PV quase não muda nada.

---

## 3. Paste para o Showdown

```
Dondozo @ Leftovers
Ability: Oblivious
Level: 50
EVs: 32 HP / 32 Atk / 2 Spe
Adamant Nature
- Order Up
- Wave Crash
- Earthquake
- Protect

Tatsugiri-Droopy @ Tatsugirinite
Ability: Commander
Level: 50
EVs: 8 HP / 32 SpA / 26 Spe
Timid Nature
- Draco Meteor
- Muddy Water
- Icy Wind
- Protect

Ninetales-Alola @ Light Clay
Ability: Snow Warning
Level: 50
EVs: 32 HP / 8 SpA / 26 Spe
Timid Nature
- Aurora Veil
- Blizzard
- Moonblast
- Protect

Heatran @ Heatranite
Ability: Flash Fire
Level: 50
EVs: 16 HP / 32 SpA / 18 Spe
Modest Nature
- Heat Wave
- Earth Power
- Flash Cannon
- Protect

Rillaboom @ Assault Vest
Ability: Grassy Surge
Level: 50
EVs: 32 HP / 20 Atk / 14 SpD
Adamant Nature
- Fake Out
- Grassy Glide
- High Horsepower
- U-turn

Whimsicott @ Focus Sash
Ability: Prankster
Level: 50
EVs: 2 HP / 32 SpA / 32 Spe
Timid Nature
- Tailwind
- Encore
- Taunt
- Moonblast
```

**Conferências:** 66 SP em cada Pokémon, máximo 32 por atributo. Seis itens diferentes (Leftovers, Tatsugirinite, Light Clay, Heatranite, Assault Vest, Focus Sash) e seis espécies diferentes. Todos os golpes e habilidades foram conferidos em `data/pokemon/<nome>.md`. As duas Mega Stones (Tatsugirinite e Heatranite) podem coexistir.

---

## 4. Checklist de montagem no jogo

Custos de guias da comunidade (não oficiais; veja `docs/regras-e-mecanicas.md`). Confira o preço na loja antes de comprar.

| Pokémon | Habilidade | Natureza | Itens e golpes |
|---|---|---|---|
| Dondozo | Oblivious (não é a oculta) | Adamant (500 VP se precisar mudar) | Leftovers |
| Tatsugiri | Commander (normal) | Timid | Tatsugirinite (cerca de 2.000 VP) |
| Ninetales-Alola | **Snow Warning é oculta** (cerca de 500 VP) | Timid | Light Clay |
| Heatran | Flash Fire (normal) | Modest | Heatranite (cerca de 2.000 VP) |
| Rillaboom | **Grassy Surge é oculta** (cerca de 500 VP) | Adamant | Assault Vest (item novo na M-D) |
| Whimsicott | Prankster (normal) | Timid | Focus Sash |

Também: 66 SP por Pokémon (cerca de 330 VP cada), mais troca de golpe quando o Pokémon não vier com o golpe (cerca de 250 VP por golpe).

---

## 5. Ordem de velocidade

Velocidades do time, do mais rápido ao mais lento (nível 50, calculadas pelo `calc.js`):

| Pokémon | Vel | Passa (velocidade máxima do adversário) | Perde para |
|---|---|---|---|
| Whimsicott | 184 | Latios 178, Garchomp 169, Mega Charizard Y 167 | Sneasler, Mega Salamence e Mega Froslass 189, Talonflame 195, Mega Raichu Y 200, Regieleki 277 |
| Ninetales-Alola | 170 | Garchomp 169, Mega Charizard Y 167 | Latios 178, Whimsicott 184 |
| Mega Tatsugiri | 151 | Rillaboom e Archaludon 150, Gholdengo 149, Regidrago 145, Basculegion 143, Heatran 141 | Mega Charizard Y 167, Garchomp 169 |
| Tatsugiri (normal) | 140 | Incineroar, Primarina e Farigiraf 123 | Heatran 141, Basculegion 143, Regidrago 145 |
| Heatran | 115 | Incineroar e Primarina sem natureza de Velocidade 112, Kingambit 112 | Incineroar, Primarina e Farigiraf com natureza de Velocidade 123 |
| Rillaboom | 105 | Kingambit sem natureza 102 | Heatran 115, Incineroar e Primarina 112 |
| Mega Heatran | 105 | Kingambit sem natureza 102 | os mesmos do Rillaboom |
| Dondozo | 57 (114 com Commander) | com Commander passa Incineroar e Primarina neutros 112 | Incineroar e Primarina com natureza de Velocidade 123 |

**Velocidades de adversários (máximas):** Regieleki 277, Mega Raichu Y 200, Talonflame 195, Sneasler e Mega Salamence e Mega Froslass 189, Latios 178, Mega Garchomp Z 223, Garchomp 169, Mega Charizard Y 167, Regidrago 145, Basculegion 143, Heatran 141, Incineroar e Primarina e Farigiraf 123, Kingambit 112.

**Sob controle de velocidade:**

| Pokémon | Vel no Tailwind (×2) | Observação |
|---|---|---|
| Whimsicott | 368 | passa tudo menos o Regieleki (277 sem Tailwind) |
| Ninetales | 340 | |
| Mega Tatsugiri | 302 | |
| Heatran | 230 | |
| Dondozo +2 | 228 | |

**Icy Wind** do Tatsugiri deixa o adversário em ×2/3 (por exemplo Garchomp 169 → 112, Mega Raichu Y 200 → 133), e a Mega Tatsugiri (151) passa os dois. Sem Trick Room no time. Se o adversário usar Trick Room, o Dondozo (57) fica lento demais para aproveitar sozinho; use Taunt ou Fake Out no setter.

---

## 6. Aberturas (leads)

| Abertura | No banco | Turno 1 | Turno 2 | Quando usar |
|---|---|---|---|---|
| **Ninetales + Rillaboom** | Dondozo, Tatsugiri | Aurora Veil e Fake Out no mais perigoso | U-turn trazendo o Tatsugiri, depois Dondozo com Veil | Principal, contra times ofensivos e Tailwind |
| **Dondozo + Tatsugiri** | Ninetales, Rillaboom | Commander liga sozinho; Dondozo dá Protect | Wave Crash +2 | Contra times sem Haze, Perish Song, Elétrico e Grama fortes |
| **Whimsicott + Heatran** | Dondozo, Tatsugiri ou Rillaboom | Taunt no Haze ou no setter, Heat Wave | Tailwind se a velocidade decidir | Contra Primarina, Milotic, Froslass e Trick Room |
| **Ninetales + Heatran** | Dondozo, Tatsugiri | Aurora Veil, Heat Wave ou Earth Power | Troca com o Dondozo | Contra Garchomp e Terra (Veil e neve cobrem) |

Se a Ninetales sofrer Fake Out no turno 1, o Veil só sai no turno 2. Por isso o Rillaboom abre ao lado dela: o Fake Out dele pega o adversário que ia fazer o mesmo.

---

## 7. Prévia: quem levar

| Tipo de adversário | Leve estes 4 | Abertura |
|---|---|---|
| Ofensivo padrão | Ninetales, Rillaboom, Dondozo, Tatsugiri | Ninetales + Rillaboom |
| Trick Room | Whimsicott, Heatran, Rillaboom, Ninetales | Whimsicott + Heatran |
| Tailwind | Ninetales, Rillaboom, Dondozo, Tatsugiri | Ninetales + Rillaboom |
| Commander adversário | Heatran, Rillaboom, Ninetales, Whimsicott | Heatran + Rillaboom (Earth Power em Heatran, Grama no Dondozo) |
| Chuva | Rillaboom, Ninetales, Heatran, Dondozo | Rillaboom + Heatran, **sem confiar no Veil** (a chuva troca a neve) |
| Sol | Rillaboom, Dondozo, Tatsugiri, Whimsicott | Dondozo + Tatsugiri (evite a Ninetales) |
| Regidrago (ou Incineroar + Regidrago) | Ninetales, Whimsicott, Dondozo, Tatsugiri | Ninetales + Whimsicott (imunes a Dragão), Heatran em casa |
| Muitas Fadas | Heatran, Ninetales, Dondozo, Tatsugiri | Ninetales + Heatran |
| Espelho (Commander) | Whimsicott, Heatran, Rillaboom, Ninetales | Whimsicott + Rillaboom (Haze e Taunt) |
| Primarina, Milotic ou Froslass | Whimsicott, Heatran, Rillaboom, Ninetales | Whimsicott + Heatran, deixe o Dondozo em casa |

**Regra da Mega:** se você leva Dondozo + Tatsugiri, a Mega é a Tatsugiri. Se não leva os dois, a Mega é o Heatran. Levar as duas pedras não custa nada: o item do Tatsugiri não faz nada dentro do Dondozo, e o adversário não vê itens.

---

## 8. Matchups contra o meta

Usos do Pikalytics de 05/12/2026 (9.056 jogos). Spreads adversários dos mais usados do Showdown.

1. **Rillaboom (42,6%).** Seu Rillaboom tem Fake Out e Grassy Glide também. O Grassy Glide do Rillaboom adversário (Miracle Seed, 24/32/0/0/4/6) no Dondozo +2 com Grassy Terrain tira 28–33%. O Wave Crash +2 no Rillaboom tira 51–61%. **Responda com:** o Wave Crash do Dondozo +2 (51–61% num Rillaboom com Assault Vest e spread 24/32/0/0/4/6), o Heat Wave do Heatran (58–69% no mesmo Rillaboom) e o Blizzard da Ninetales (36–43%).
2. **Heatran (30,6%).** O adversário tem os mesmos pontos fracos que o seu. **Responda com:** Earth Power do Heatran (mata, 109–129%), High Horsepower do Rillaboom (103–123%), Earthquake do Dondozo +2 (148–176%) e Wave Crash do Dondozo +2 (179–210%). Cuidado com a Vel: o seu é 115, o dele pode ser 141.
3. **Sneasler (28,2%).** Fake Out e Close Combat. O Close Combat mata o Heatran (119–140%) e quase mata a Mega Tatsugiri (82–97%). O Dire Claw com neve tira 71–84% da Ninetales (47–56% com Veil). **Responda com:** Fake Out do Rillaboom (22–26%) e o Dondozo (o Close Combat tira só 20–24% do Dondozo com Commander).
4. **Whimsicott (77% levado).** Prankster Tailwind, Taunt e Encore. Seu Whimsicott empata na Vel (184), então o Taunt vem do mais rápido. O Heat Wave do Heatran mata (123–146%).
5. **Regidrago (55% de vitória, o melhor do top 10).** O Pikalytics ainda não mostra os sets dele; calculei dois: **Choice Specs** (Modest 2/0/0/32/0/32: Dragon Energy, Draco Meteor, Earth Power) e **Life Orb físico** (Adamant 2/32/0/0/0/32: Dragon Claw, Earthquake, Ice Fang, Hammer Arm). É suposição minha. Vel dele: 132 neutro e 145 com natureza de Velocidade.
   - **Contra o seu time (todos de calc.js):**
     - **Ninetales e Whimsicott são imunes a Dragão** (Fada). Dragon Energy, Draco Meteor, Dragon Claw e Outrage não fazem nada neles. Ele só os pressiona com golpes de cobertura: Earth Power (Ninetales 39–47%, Whimsicott 33–39%), Hammer Arm (Ninetales 32–38%, Whimsicott 29–33%) e Ice Fang no Whimsicott (74–89%).
     - **Dondozo com Commander (+2)** aguenta: Dragon Energy 54–64%, Draco Meteor 63–75% (os dois com Specs, 2HKO após o Leftovers), Dragon Claw 21–26%. **Sem o Commander** o Draco Meteor e o Dragon Energy dão OHKO (126–149% e 109–128%). Ele é mais rápido que o Dondozo (114), então ataca primeiro.
     - **Heatran é o ponto fraco:** Earth Power com Specs dá OHKO (150–176% na forma normal, 117–139% na Mega) e o Earthquake com Life Orb também (109–129%). Ele passa o Heatran em velocidade (132 ou 145 contra 115). **Não abra com o Heatran contra Regidrago.**
     - **Rillaboom:** Draco Meteor com Specs tira 86–101% (6% de chance de matar), Dragon Energy 74–87%, Dragon Claw 65–77%. O Earth Power e o Earthquake mal o machucam (7–16%, Grassy Terrain).
     - **Tatsugiri fora do Commander morre de qualquer Dragão** (Dragon Claw 244–289% na forma normal, 178–212% na Mega). Mantenha-o dentro do Dondozo.
   - **Suas respostas:** o **Order Up do Dondozo +2** (Dragão, superefetivo) tira 93–110% (56% de chance de matar; sem o Commander 47–55%) e é melhor que o Wave Crash (52–62%). O Moonblast da Ninetales tira 53–63% e o do Whimsicott 62–74% (os dois 2HKO). O Blizzard da Ninetales tira 46–55%. A Mega Tatsugiri mata em um golpe (186–219%) e é mais rápida que ele (151 contra 145). Heatran e Rillaboom causam pouco nele (Earth Power 31–36%, Flash Cannon 41–48%, High Horsepower 30–36%), então não confie neles para derrubá-lo.
   - **Plano:** contra Regidrago, abra com **Ninetales + Whimsicott** (os dois imunes aos golpes principais dele) e leve Dondozo + Tatsugiri; deixe o Heatran em casa se puder.
6. **Gholdengo (50,7%).** Make It Rain e Shadow Ball. O Make It Rain +2 no Dondozo tira só 15–18% (Aço é resistido por Água) e o Shadow Ball tira 28–34%. **Responda com:** Earth Power do Heatran (56–67%) e Wave Crash do Dondozo (94–111%, 69% de chance de matar).
7. **Incineroar (46,9%).** Intimidate. O Dondozo tem Oblivious e é imune ao Intimidate, mas o Rillaboom e os outros perdem Atq. Flare Blitz mata o Rillaboom (108–129%) e o Wave Crash +2 mata o Incineroar (193–229%). **Responda com:** Dondozo e Earth Power do Heatran (55–64%).
8. **Garchomp (48%).** Earthquake com Life Orb: 75% de chance de matar o Heatran no Grassy Terrain (94–114%), sem terreno dá OHKO. A Ninetales aguenta o Earthquake com neve (42–51%). **Responda com:** Blizzard (106–125%, OHKO) e Draco Meteor da Mega Tatsugiri.
9. **Regieleki (51,5%).** Thunderbolt com Specs tira 75–89% do Dondozo +2 (e tira 152–178% sem Commander). Vel 277. **Responda com:** Earth Power do Heatran (124–147%, OHKO) e High Horsepower do Rillaboom (119–140%, OHKO).
10. **Basculegion (51,2%).** Wave Crash mata o Heatran (186–220%). **Responda com:** Grassy Glide do Rillaboom (88–105%, 31% de chance de matar; 68–80% sem o terreno) e Fake Out.
11. **Primarina (55,2%), Froslass (55,3%) e Milotic.** São os piores matchups do Dondozo no Pikalytics (Dondozo vence 34%, 42% e 35%). Haze, Perish Song e o Moonblast +0 tira 31–37% do Dondozo +2 (62–73% sem Commander). **Responda com:** Whimsicott Taunt primeiro, depois Heatran e Rillaboom. Não leve o Tatsugiri nesse caso.
12. **Mega Charizard Y (50,9%).** Sol troca a neve. O Heat Wave mata a Ninetales (128–151%) e quase mata o Rillaboom (88–104%, 19% de chance). **Responda com:** Fake Out e Wave Crash do Dondozo.
13. **Mega Raichu Y (53,2%).** Zap Cannon (100% de precisão com No Guard) tira 56–66% do Dondozo +2. **Responda com:** Earth Power do Heatran e Fake Out.
14. **Farigiraf (52,9%).** Armor Tail bloqueia Fake Out, Grassy Glide e Prankster. **Responda com:** Heat Wave do Heatran e Earth Power. Taunt do Whimsicott falha por causa do Armor Tail.

---

## 9. Cálculos-chave

Todos de `node calc/calc.js dano`, com as condições indicadas.

| # | Cálculo | Resultado | Condições |
|---|---|---|---|
| 1 | Wave Crash do Dondozo no Primarina (Quiet, 32/0/32/0/2/0) | 47,6–56,1% (84,8% de chance de 2HKO) | Dondozo com +2 em tudo (Commander). Sem o Commander: 24,1–28,3% |
| 2 | Wave Crash do Dondozo no Gholdengo (27/0/12/0/17/10) | 94,2–111,1% (68,8% de chance de OHKO) | Dondozo +2. Sem o Commander: 47,6–56,1% |
| 3 | Earthquake do Dondozo no Heatran (32/0/2/32/0/0) | 147,5–175,8% (OHKO) | Dondozo +2. Sem Commander: 74,7–88,9% |
| 4 | Thunderbolt do Regieleki (Specs, Modest 2/0/0/32/0/32) no Dondozo | 75,5–89,5% (2HKO) | Dondozo +2. **Sem o Commander: 151,8–178,2% (OHKO)** |
| 5 | Grassy Glide do Rillaboom (Miracle Seed, 24/32/0/0/4/6) no Dondozo | 28–33,5% (possível 5HKO) | Grassy Terrain, Dondozo +2. Sem terreno: 42–49,8% |
| 6 | Heat Wave do Heatran (Modest 2/0/0/32/0/32) na Ninetales | 74,4–87,8% (2HKO) | Com ou sem neve (o Heat Wave não muda); com Veil: 49,4–58,3% |
| 7 | Dire Claw do Sneasler (White Herb) na Ninetales | 71,1–84,4% (2HKO) | **Com neve.** Sem neve: 106,7–126,7% (OHKO). Com neve e Veil: 47,2–56,1% |
| 8 | Blizzard da Ninetales no Garchomp (Jolly 2/32/0/0/0/32) | 105,9–125,4% (OHKO) | Neve. Mega Salamence: 107–127,9% (OHKO) |
| 9 | Draco Meteor da Mega Tatsugiri no Regidrago | 185,7–218,9% (OHKO) | **Forma Mega, com o +1 do Special Order**. Garchomp: 210,8–249,7%. Mega Salamence: 216,3–255,8% |
| 10 | Close Combat do Sneasler na Tatsugiri | 82,1–97,4% (2HKO) | **Só na forma Mega**. Forma normal: 111,9–133,1% (OHKO) |
| 11 | Earthquake do Garchomp (Life Orb, Adamant 2/32/0/0/0/32) no Heatran | 94,5–114,3% (75% de chance de OHKO) | **Grassy Terrain**. Sem terreno: 191,2–225,8% (OHKO garantido) |
| 12 | Heat Wave do Mega Charizard Y no Rillaboom (32/20/0/0/14/0) | 87,9–104,3% (19% de chance de OHKO) | Sol e Grassy Terrain. Sem sol e sem terreno: 58–69,6% |
| 13 | Earth Power do Heatran no Regieleki | 123,6–146,5% (OHKO) | Heatran forma normal |
| 14 | High Horsepower do Rillaboom no Heatran (32/0/2/32/0/0) | 103–123,2% (OHKO) | Grassy Terrain; igual com ou sem |
| 15 | Earth Power do Regidrago (Choice Specs, Modest 2/0/0/32/0/32) no Heatran | 149,5–175,8% (OHKO) | Heatran forma normal. Na forma Mega: 116,5–138,5% (OHKO) |
| 16 | Draco Meteor do Regidrago (Choice Specs) no Dondozo | 63–74,7% (2HKO após o Leftovers) | Dondozo +2 (Commander). **Sem o Commander: 126,1–148,6% (OHKO)** |
| 17 | Draco Meteor do Regidrago (Choice Specs) no Rillaboom | 85,5–100,5% (6,3% de chance de OHKO) | Grassy Terrain (igual sem terreno) |
| 18 | Order Up do Dondozo no Regidrago (Modest 32/0/0/32/2/0) | 93,2–110,1% (56,3% de chance de OHKO) | Dondozo +2 (Commander). Sem o Commander: 46,9–55,4% |
| 19 | Dragon Claw do Regidrago (Life Orb, Adamant 2/32/0/0/0/32) na Ninetales ou no Whimsicott | 0% (imunes) | Earth Power com Specs: Ninetales 39,4–46,7% (neve), Whimsicott 32,8–38,7% |

---

## 10. Fraquezas do time

| Tipo | Quem é fraco | Quem resiste ou é imune |
|---|---|---|
| Terra | Heatran (4x) | Rillaboom e Whimsicott resistem |
| Água | Heatran (2x) | Dondozo, Rillaboom, Whimsicott resistem; Tatsugiri (1/4) |
| Elétrico | Dondozo (2x) | Rillaboom e Whimsicott resistem |
| Grama | Dondozo (2x) | Heatran (1/4), Rillaboom e Whimsicott resistem |
| Aço | Ninetales (4x), Whimsicott (2x) | Heatran (1/4), Dondozo e Tatsugiri resistem |
| Fogo | Ninetales, Rillaboom e Whimsicott (2x) | Heatran imune (Flash Fire), Dondozo resiste, Tatsugiri (1/4) |
| Veneno | Ninetales e Rillaboom (2x), Whimsicott (4x) | Heatran imune |
| Lutador | Heatran (2x) | Whimsicott resiste |
| Fada | Tatsugiri (2x) | Heatran (1/4) resiste |
| Dragão | Tatsugiri (2x) | Heatran resiste; Ninetales e Whimsicott imunes |
| Gelo | Rillaboom e Whimsicott (2x) | Dondozo, Heatran (1/4) e Ninetales resistem |
| Voador | Rillaboom e Whimsicott (2x) | Heatran resiste |
| Pedra | Ninetales (2x) | |

**Os maiores buracos são Veneno e Fogo**, que atingem três do time cada. O Heatran cobre os dois (imune a Veneno e a Fogo), e o Dondozo e o Tatsugiri resistem a Fogo. Contra Veneno só o Heatran protege, então leve-o quando o adversário tiver Sneasler (Dire Claw) ou outros golpes de Veneno.

**Fraquezas estratégicas:**
1. **Haze e Perish Song** (Primarina, Milotic, Froslass) desmontam o Commander. Resposta: Taunt do Whimsicott ou não levar o Dondozo.
2. **Troca de clima** (sol, chuva) desliga a neve e o Aurora Veil e deixa a Ninetales vulnerável (Heat Wave de Mega Charizard Y, 128–151%).
3. **Regidrago** (o de melhor taxa de vitória): mata o Heatran com Earth Power ou Earthquake e mata o Tatsugiri fora do Commander. Resposta: Ninetales e Whimsicott (imunes a Dragão) e o Order Up do Dondozo.
4. **Armor Tail do Farigiraf** bloqueia Fake Out e Prankster, e quebra o plano do turno 1.
5. **Dondozo e Tatsugiri presos:** enquanto o Commander está ligado nenhum dos dois pode trocar, e o Perish Song atinge os dois. Se o adversário matar o Dondozo antes da hora, o Tatsugiri fica livre, mas ainda sem Mega e sem o +2.

---

## 11. Vantagens

- O Dondozo com Commander fica +2 em tudo (e +1 em Def com o Order Up da Droopy), e o Tatsugiri dentro dele não pode ser atingido.
- Aurora Veil de 8 turnos (Light Clay) ligado pela própria Snow Warning da Ninetales, sem precisar de um segundo Pokémon de Gelo.
- Cobertura de Fada (Flash Cannon), Gelo (Blizzard), Terra (Earth Power) e Dragão (Moonblast, Draco Meteor).
- Dois fechadores diferentes: Mega Tatsugiri (Dragão e Água) e Mega Heatran (Fogo e Aço).
- A Ninetales e o Whimsicott são imunes a Dragão, o que ajuda contra o Regidrago.
- Surpresa: o adversário não vê a Mega Tatsugiri nem o Light Clay no ranked sem team sheet.

---

## 12. Plano de jogo

1. **Início (turnos 1 e 2):** ligue a neve e o Aurora Veil com a Ninetales e use o Fake Out do Rillaboom na ameaça mais forte. Se o adversário tem Haze, Perish Song ou Trick Room, comece com o Whimsicott e use Taunt primeiro.
2. **Meio:** traga o Dondozo e o Tatsugiri com U-turn ou com troca. O Commander liga sozinho quando os dois estão no campo. O Dondozo ataca com Wave Crash e Earthquake (nunca com o Heatran ao lado). Mantenha o Veil e o terreno ligados.
3. **Fim:** quando o Dondozo cai, o Tatsugiri fica livre e age no turno seguinte. Mega Evolua a Tatsugiri nesse turno e use Draco Meteor. Se o Dondozo não for levado, use a Mega Heatran para o mesmo papel.

**Quando Mega Evoluir:** só uma Mega por batalha. A Mega Tatsugiri só evolui depois do Dondozo cair (ela não age dentro dele e a Mega não tem Commander). Se o Heatran for o seu fechador na partida, guarde a Mega para ele.

---

## 13. Erros comuns e ajustes

**Erros comuns:**
- Usar Earthquake com o Heatran ao lado do Dondozo: o Heatran leva 4x e morre.
- Mega Evoluir o Tatsugiri antes do Dondozo cair: ele perde o Commander.
- Confiar no Aurora Veil depois que o clima mudou. O Veil precisa de neve.
- Tentar trocar Dondozo e Tatsugiri: os dois ficam presos.
- Esquecer que o Perish Song atinge o Tatsugiri mesmo dentro do Dondozo.

**Trocas possíveis (todos os golpes conferidos na base):**
- Se enfrenta muito Haze e Perish Song: troque o Rillaboom por Incineroar (Fake Out e Parting Shot) ou deixe o Dondozo em casa.
- Se não gostar do Tailwind do Whimsicott: troque por Helping Hand.
- Se não gostar dos 85% do Muddy Water: troque por Dragon Pulse no Tatsugiri.
- Se enfrenta muito Primarina e Milotic: coloque Taunt no Heatran no lugar do Flash Cannon (ele aprende Taunt).
- Se enfrenta muito Garchomp: use Heatran 32/0/0/32/0/2 (Vel 99); ainda tem 25% de chance de morrer no Earthquake do Garchomp em Grassy Terrain.

---

## Veredito honesto

É um time **jogável e bom, mas médio (nota B)** para o ranked da M-D. Os números do Pikalytics (05/12) não ajudam o Commander: o Dondozo vence 50,6% e o Tatsugiri 50%, e a dupla vence só 47,6% quando joga junta, abaixo da média. O Heatran (50,1%) e o Rillaboom (51,2%) são os dois mais usados e estão na média. Os pontos fortes são o Aurora Veil e o Taunt, que cobrem o ponto fraco clássico do Commander. Os pontos fracos são o Regidrago (mata o Heatran e o Tatsugiri fora do Commander), Haze e Perish Song, a troca de clima (sol, chuva) e o Heatran lento (115) contra os Incineroar e Primarina com natureza de Velocidade (123). A amostra é de apenas três dias de formato, então tudo isso pode mudar com a primeira tier list (prevista para 09/12/2026).

Cálculos de `node calc/calc.js` em 2026-12-05. Spreads adversários da regulação anterior e suposições para Heatran, Regieleki e Regidrago.

---

## Histórico de mudanças

- **2026-12-05:** criação do documento (Heatran com Flash Cannon no lugar de Taunt).
- **2026-12-05:** adicionados os cálculos do Regidrago atacando o time (seção 8, item 5; seção 9, linhas 15 a 19; seção 7 e seção 10). Sets do Regidrago assumidos (Specs e Life Orb físico), porque ainda não há estatísticas da M-D.
