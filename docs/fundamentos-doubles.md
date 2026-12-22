# Fundamentos de Doubles (VGC) aplicados ao Champions

Checklist que todo time precisa passar antes de ser entregue.

## 1. As 6 funções que um time precisa cobrir

1. **Controle de velocidade:** Tailwind, Trick Room, Icy Wind, Electroweb, Thunder Wave/Nuzzle, Scary Face, ou um Choice Scarf. Pelo menos um, de preferência dois tipos diferentes.
2. **Controle do turno 1:** Fake Out, Follow Me/Rage Powder, Intimidate, Wide Guard, Protect bem usado. Sem isso, o adversário ganha a iniciativa.
3. **Dano consistente:** pelo menos 2 atacantes que causam dano sem precisar de setup. De preferência um físico e um especial, para o Intimidate ou o Assault Vest não pararem os dois.
4. **Respostas aos arquétipos do momento:** o que fazer contra Trick Room, Tailwind, Commander, chuva, sol e Fadas.
5. **Cobertura defensiva:** nenhum tipo pode acertar 3 ou mais Pokémon com dano dobrado sem que alguém resista. Atenção especial a Terra, Lutador, Fada e Gelo, que são os tipos mais comuns no meta.
6. **Plano B:** se a Mega ou o combo principal cair, os outros ainda ganham o jogo?

## 2. Regras práticas

- **Protect** em quase todos que não usam Choice ou Assault Vest. Exceções: suporte com Fake Out e pivô, ou Pokémon que querem trocar muito.
- **Golpes em área** (Heat Wave, Rock Slide, Hyper Voice, Dazzling Gleam, Make It Rain, Muddy Water, Earthquake) causam 0,75x em cada alvo, mas pressionam os dois lados. Earthquake e Surf acertam o parceiro.
- **Prioridade:** Fake Out (+3), Extreme Speed (+2), Grassy Glide (+1 no Grassy Terrain), Sucker Punch, Aqua Jet, Bullet Punch, Ice Shard, Prankster (+1 em golpes de status). São bloqueados por Psychic Terrain (contra quem está no chão), Armor Tail, Queenly Majesty e Dazzling. O Prankster falha contra Sombrios.
- **Trick Room** dura 5 turnos (4 de efeito), prioridade −7. Usar Trick Room com ele ativo cancela.
- **Tailwind** dura 4 turnos contando o turno em que é usado.
- **Intimidate** é punido por Defiant (Kingambit), Competitive, Contrary, Mirror Herb e Adrenaline Orb, e ignorado por Oblivious, Own Tempo, Inner Focus e Scrappy.
- **Focus Sash** é quebrada por Fake Out, golpes multi-hit, clima e Rocky Helmet.
- **Choice Scarf/Band/Specs** prendem no golpe até trocar. Bons em quem troca bastante. Ruins em suporte.
- **Ranked sem Open Team Sheet:** o adversário não sabe itens nem golpes. Scarf inesperado, golpes de cobertura e duas Megas no time são armas reais. Com lista aberta (torneios), item e golpe escondidos deixam de contar; duas Megas continuam valendo, porque a escolha é na hora.
- **Duas Mega Stones** no mesmo time são permitidas (só uma evolui por partida). Aumenta a flexibilidade na prévia.

## 3. Arquétipos mais comuns

| Arquétipo | Peças típicas | Como vence | Como perde |
|---|---|---|---|
| Tailwind ofensivo | Whimsicott (Prankster), Talonflame, Mega Salamence, Emolga + atacantes | Dobra a velocidade e derruba antes de apanhar | Trick Room, Fake Out no setter, Icy Wind |
| Trick Room | Farigiraf (Armor Tail), Indeedee-F, Reuniclus, Grumpig + lentos fortes (Mega Heatran, Torkoal, Mamoswine) | Lentos fortes atacam primeiro por 4 turnos | Taunt, Imprison, dano rápido no setter, esperar o TR acabar |
| Sol | Mega Charizard Y, Torkoal, Ninetales + Chlorophyll | Fogo forte, Água enfraquecida | Troca de clima, Pedra, Heatran adversário |
| Chuva | Pelipper, Politoed + Archaludon, Basculegion, Swift Swim | Água e Electro Shot sem carga | Troca de clima, Grama, Rillaboom |
| Commander | Dondozo + Tatsugiri | +2 em tudo no Dondozo | Haze, Perish Song, Mirror Herb, Grama e Elétrico fortes |
| Balance com Fake Out | Rillaboom, Incineroar, Sneasler + atacantes | Controle do turno, pressão constante | Times de setup bem protegidos |
| Psychic Terrain | Indeedee-F + Expanding Force (Armarouge, Espathra) | Área forte e imunidade a prioridade | Sombrios, troca de terreno |

## 4. Antes de entregar o time, confira

- [ ] Todos os golpes estão no learnset (`data/pokemon/<nome>.md`).
- [ ] Habilidades e itens existem no Champions (`data/abilities.md`, `data/items.md`).
- [ ] Nenhum item repetido. Nenhuma espécie repetida.
- [ ] Spreads saíram do otimizador (`node calc/calc.js spread`) com metas reais; somam até 66 SP, no máximo 32 por atributo.
- [ ] Velocidades calculadas e comparadas com o meta real.
- [ ] Existe resposta para Trick Room, Tailwind, Commander e Fadas.
- [ ] `node calc/calc.js nucleos` rodado; há resposta explícita para Rillaboom, Regidrago e os núcleos de `meta/nucleos.json` → `prioridade_de_resposta`.
- [ ] Nenhum tipo acerta 3 ou mais com dano dobrado sem resistência no time.
- [ ] Cada ameaça do topo do meta tem ao menos 2 respostas no time (`node calc/calc.js respostas <ameaça>` ajuda a achar candidatos).
- [ ] Prévia: para cada arquétipo comum (Trick Room, Tailwind, Sol, Chuva) existe uma escolha de 4 definida.
- [ ] Há pelo menos uma forma de trocar com vantagem (Parting Shot, U-turn, Volt Switch, Eject Button ou Fake Out + troca).
- [ ] Há resposta para o clima do adversário (seu próprio clima, habilidade ou golpe que não depende dele).
- [ ] O time funciona em MD3 com lista aberta: há um segundo lead, a surpresa vale mesmo revelada e os matchups ruins estão assumidos.
- [ ] Usou as mudanças do Champions (`data/champions-changes.md`) e não os valores de SV.
