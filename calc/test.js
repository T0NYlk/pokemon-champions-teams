#!/usr/bin/env node
// Testes da calculadora. Rodam no GitHub Actions a cada atualização do motor.
'use strict';
const {cmdDano, cmdSpread, statsOf, calc, damageRange} = require('./calc.js');

let falhas = 0;
function ok(cond, msg, extra) {
  console.log(`${cond ? 'OK  ' : 'FALHA'} ${msg}${extra !== undefined ? ' -> ' + JSON.stringify(extra) : ''}`);
  if (!cond) falhas++;
}

// 1. Fórmula de atributos do Champions
const inc = statsOf({species: 'Incineroar', nature: 'Careful', sp: '32/0/2/0/32/0'});
ok(inc.hp === 202 && inc.def === 112 && inc.spd === 156, 'Incineroar Careful 32/0/2/0/32/0 = 202 PV / 112 Def / 156 DefEsp', inc);
const chomp = statsOf({species: 'Garchomp', nature: 'Jolly', sp: '0/32/0/0/0/32'});
ok(chomp.spe === 169, 'Garchomp Jolly 32 Vel = 169', chomp.spe);
const zang = statsOf({species: 'Zangoose', nature: 'Jolly', sp: '2/32/0/0/0/32'});
ok(zang.spe === 156 && zang.hp === 150, 'Zangoose Jolly 2/32/0/0/0/32 = 150 PV / 156 Vel', zang);

// 2. Toxic Boost 2x no Champions
const def = {species: 'Incineroar', nature: 'Careful', sp: '32/0/2/0/32/0'};
const tb = calc({species: 'Zangoose', ability: 'Toxic Boost', nature: 'Jolly', sp: '2/32/0/0/0/32', status: 'psn'}, def, 'Close Combat');
const im = calc({species: 'Zangoose', ability: 'Immunity', nature: 'Jolly', sp: '2/32/0/0/0/32', status: 'psn'}, def, 'Close Combat');
const ratio = damageRange(tb)[1] / damageRange(im)[1];
ok(ratio > 1.9 && ratio < 2.1, 'Toxic Boost dobra o dano (Champions)', +ratio.toFixed(2));

// 3. Comando dano
const d = cmdDano({
  atacante: {species: 'Charizard-Mega-Y', nature: 'Timid', sp: '0/0/0/32/2/32'},
  defensor: def,
  golpe: 'Heat Wave',
  campo: {weather: 'sol'},
});
ok(d[0].porcentagem[1] > 0 && /Heat Wave/.test(d[0].resumo), 'dano: Mega Charizard Y Heat Wave no sol', d[0].resumo);

// 4. Golpe e Pokémon inexistentes dão erro
let erro = '';
try { cmdDano({atacante: def, defensor: def, golpe: 'Golpe Que Nao Existe'}); } catch (e) { erro = e.message; }
ok(/desconhecido/.test(erro), 'golpe inexistente gera erro', erro);

// 5. Otimizador: aguentar + passar
const sp = cmdSpread({
  pokemon: {species: 'Incineroar', item: 'Sitrus Berry', ability: 'Intimidate'},
  naturezas: ['Careful', 'Adamant'],
  metas: [
    // Close Combat do Sneasler depois do Intimidate (-1 Atq)
    {tipo: 'aguentar', atacante: {species: 'Sneasler', nature: 'Adamant', sp: '0/32/0/0/0/32', ability: 'Unburden', boosts: {atk: -1}}, golpe: 'Close Combat'},
    {tipo: 'aguentar', atacante: {species: 'Charizard-Mega-Y', nature: 'Modest', sp: '0/0/0/32/0/32'}, golpe: 'Heat Wave', campo: {weather: 'sol'}},
  ],
  sobra_em: ['atk', 'hp'],
});
const best = sp.find(r => r.possivel);
ok(!!best, 'otimizador achou spread', best ? best.sp : sp.map(r => `${r.natureza}: ${r.notas.join('; ')}`));
// sem Intimidate, o mesmo Close Combat deve ser impossível de aguentar ou exigir muito: só mostra
const cc = cmdDano({atacante: {species: 'Sneasler', nature: 'Adamant', sp: '0/32/0/0/0/32'}, defensor: {species: 'Incineroar', nature: 'Impish', sp: '32/0/32/0/2/0'}, golpe: 'Close Combat'});
console.log('INFO ', cc[0].resumo);
if (best) {
  const parts = best.sp.split('/').map(Number);
  ok(parts.reduce((a, b) => a + b, 0) <= 66 && parts.every(v => v <= 32), 'spread respeita 66/32', best.sp);
  ok(best.checagem.every(c => c.dano[1] < c.pv_defensor), 'spread final realmente aguenta os golpes', best.checagem.map(c => c.porcentagem));
}

// 6. Otimizador: velocidade mínima para passar Garchomp Jolly
const sp2 = cmdSpread({
  pokemon: {species: 'Latios', nature: 'Timid'},
  metas: [{tipo: 'passar', pokemon: {species: 'Garchomp', nature: 'Jolly', sp: '0/0/0/0/0/32'}}],
  sobra_em: ['spa', 'hp'],
});
const lat = sp2[0];
const latSpe = lat.atributos && lat.atributos.spe;
ok(lat.possivel && latSpe > 169, 'Latios passa Garchomp Jolly (169)', `${lat.sp} -> ${latSpe}`);
const menos = statsOf({species: 'Latios', nature: 'Timid', sp: {spe: Number(lat.sp_minimo_das_metas.split('/')[5]) - 1}});
ok(menos.spe <= 169, 'e é o mínimo (1 SP a menos não passa)', menos.spe);

// 7. Condições sempre explícitas (erros reais que aconteceram)
const veil = cmdDano({
  atacante: {species: 'Sneasler', nature: 'Adamant', sp: '2/32/0/0/0/32'},
  defensor: {species: 'Ninetales-Alola', nature: 'Timid', sp: '32/0/0/8/0/26'},
  golpe: 'Dire Claw', campo: {defenderSide: {auroraVeil: true}},
})[0];
ok(veil.condicoes.some(c => /Aurora Veil/.test(c)), 'condição Aurora Veil listada', veil.condicoes);
ok(veil.sem_condicoes && veil.sem_condicoes.porcentagem[0] > 100, 'mostra o resultado SEM Veil (OHKO)', veil.sem_condicoes);
ok(/SEM Aurora Veil/.test(veil.texto_para_o_time), 'frase pronta cita o caso sem Veil', veil.texto_para_o_time);

const mega = cmdDano({
  atacante: {species: 'Sneasler', nature: 'Adamant', sp: '2/32/0/0/0/32'},
  defensor: {species: 'Tatsugiri-Droopy-Mega', nature: 'Timid', sp: '8/0/0/32/0/26'},
  golpe: 'Close Combat',
})[0];
ok(mega.condicoes.some(c => /forma Mega/.test(c)), 'forma Mega identificada', mega.condicoes);
ok(mega.outra_forma_defensor && /NÃO Mega/.test(mega.outra_forma_defensor.forma) &&
  mega.outra_forma_defensor.porcentagem[0] > 100, 'mostra a forma normal (OHKO)', mega.outra_forma_defensor);

const semNada = cmdDano({atacante: {species: 'Garchomp', nature: 'Jolly', sp: '2/32/0/0/0/32'},
  defensor: {species: 'Rillaboom', nature: 'Adamant', sp: '32/32/0/0/2/0'}, golpe: 'Dragon Claw'})[0];
ok(!semNada.sem_condicoes, 'sem condições situacionais, não duplica o cálculo');

// 8. Faixa de velocidade
const {cmdVelocidade} = require('./calc.js');
const vel = cmdVelocidade(['Incineroar'])[0];
ok(vel['neutra, 32 SP'] === 112 && vel['natureza +, 32 SP (máximo)'] === 123, 'Incineroar: 112 neutro / 123 máximo', vel);

// 9. Contra o meta (defesa e ataque)
const {cmdMeta} = require('./calc.js');
const md = cmdMeta({modo: 'defesa', top: 30, pokemon: {species: 'Ninetales-Alola', nature: 'Timid', sp: '32/0/0/8/0/26'}});
const totalMd = Object.values(md.resumo).reduce((a, b) => a + b, 0);
ok(totalMd >= 30 && md.grupos['OHKO garantido'].some(x => /Sneasler/.test(x.ameaca)),
  'meta defesa: Sneasler derruba a Ninetales sem Veil', md.resumo);
ok(Array.isArray(md.metas_sugeridas_para_spread) && md.metas_sugeridas_para_spread.every(s => s.tipo === 'aguentar'),
  'meta defesa sugere metas de spread', md.metas_sugeridas_para_spread.length);
const ma = cmdMeta({modo: 'ataque', top: 30, golpe: 'Earth Power',
  pokemon: {species: 'Heatran', nature: 'Modest', sp: '16/0/0/32/0/18'}});
const todosAlvos = Object.values(ma.grupos).flat().map(x => x.alvo).join(' ');
ok(/Regieleki/.test(todosAlvos) && /Heatran/.test(todosAlvos), 'meta inclui os Pokémon novos da regulação (sets assumidos)');
ok(ma.grupos['imune ou sem dano'].length > 0, 'meta ataque separa imunes (Voador/Levitate)', ma.grupos['imune ou sem dano'].length);

// 10. Núcleos do meta contra o seu time
const {cmdNucleos} = require('./calc.js');
const nu = cmdNucleos({time: [
  {species: 'Heatran', nature: 'Modest', sp: '32/0/0/32/2/0', ability: 'Flash Fire', golpes: ['Earth Power', 'Heat Wave']},
  {species: 'Garchomp', nature: 'Jolly', sp: '2/32/0/0/0/32', golpes: ['Earthquake', 'Dragon Claw']},
]});
ok(nu.grupos.length >= 10 && !nu.erros, 'núcleos: avalia núcleos e leads sem erro', nu.erros);
const hr = nu.grupos.find(g => g.nome === 'Heatran + Rillaboom');
ok(!!hr && hr.membros.every(m => m.resposta && m.resposta.length), 'núcleos: há respostas para Heatran + Rillaboom', hr && hr.membros.map(m => m.ameaca));
ok(Array.isArray(nu.sem_ohko_garantido), 'núcleos: lista quem fica sem OHKO garantido', nu.sem_ohko_garantido);

// 11. Legalidade: golpe que não aprende, habilidade errada, Mega herda os golpes da forma de origem
const {cmdChecar} = require('./calc.js');
const ch = cmdChecar('Incineroar: Knock Off, Fake Out');
ok(ch[0].golpes['Knock Off'] === 'NÃO aprende' && ch[0].golpes['Fake Out'] === 'aprende' && !ch[0].ok,
  'checar: Incineroar não aprende Knock Off, aprende Fake Out', ch[0].golpes);
const hab = cmdChecar({species: 'Incineroar', ability: 'Huge Power', golpes: []});
ok(!hab[0].ok && /Huge Power/.test(hab[0].avisos[0]), 'checar: habilidade que o Pokémon não tem', hab[0].avisos);
const fl = cmdChecar('Floette-Mega: Moonblast, Protect');
ok(fl[0].ok, 'checar: Mega Floette aprende os golpes da Floette-Eternal', fl[0].golpes);
const ilegal = cmdDano({atacante: {species: 'Incineroar'}, defensor: def, golpe: 'Knock Off'});
ok(ilegal[0].avisos && /^⚠️ SET ILEGAL/.test(ilegal[0].texto_para_o_time), 'dano: avisa set ilegal na frase do time', ilegal[0].avisos);
ok(!d[0].avisos, 'dano: set legal não gera aviso');

// 12. Colar o time exportado do Showdown/PokéSynergy, EV de SV e Item Clause
const {lerPaste, cmdRespostas} = require('./calc.js');
const paste = `Incineroar @ Sitrus Berry
Ability: Intimidate
EVs: 252 HP / 4 Atk / 252 SpD
Careful Nature
- Fake Out
- Parting Shot

Kingambit @ Sitrus Berry
Ability: Defiant
EVs: 2 HP / 32 Atk / 32 Spe
Adamant Nature
- Kowtow Cleave
- Sucker Punch`;
const lp = lerPaste(paste);
ok(lp.length === 2 && lp[0].species === 'Incineroar' && lp[1].golpes.length === 2, 'paste: lê 2 Pokémon com golpes', lp);
const cp = cmdChecar(paste);
ok(cp[0].avisos && cp[0].avisos.some(a => /Scarlet\/Violet/.test(a)), 'paste: avisa EV de Scarlet/Violet', cp[0].avisos);
ok(cp[1].ok, 'paste: Kingambit com 66 SP é legal', cp[1]);
ok(cp.some(x => x.time && x.avisos.some(a => /Item Clause/.test(a))), 'paste: avisa item repetido');

// 13. Respostas a uma ameaça do meta
const rs = cmdRespostas({ameaca: 'Rillaboom', quantos: 5});
ok(rs.respostas.length === 5 && !rs.erros, 'respostas: devolve 5 respostas sem erro', rs.erros);
ok(rs.respostas.every(r => r.ganha_no_1x1_de_dano), 'respostas: as primeiras ganham o 1x1', rs.respostas.map(r => r.resposta));

console.log(falhas ?`\n${falhas} teste(s) falharam` : '\nTodos os testes passaram');
process.exit(falhas ? 1 : 0);
