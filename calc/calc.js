#!/usr/bin/env node
/*
 * Calculadora de dano e otimizador de spread do Pokémon Champions.
 * Motor: @smogon/calc (github.com/smogon/damage-calc), modo Champions (gen 0),
 * o mesmo usado pela calculadora do Showdown e do Pikalytics.
 * O motor compilado fica em calc/vendor/smogon-calc (atualizado pelo GitHub Actions).
 *
 * Uso:
 *   node calc/calc.js dano   <arquivo.json | 'json'>
 *   node calc/calc.js spread <arquivo.json | 'json'>
 *   node calc/calc.js stats  <arquivo.json | 'json'>
 * Formato dos JSON: calc/README.md
 */
'use strict';
const fs = require('fs');
const path = require('path');

let C;
try {
  C = require(path.join(__dirname, 'vendor', 'smogon-calc', 'index.js'));
} catch (e) {
  console.error('Motor da calculadora não encontrado em calc/vendor/smogon-calc. Rode: bash calc/build_vendor.sh');
  process.exit(2);
}
const gen = C.Generations.get(0);
const STATS = ['hp', 'atk', 'def', 'spa', 'spd', 'spe'];
const STAT_PT = {hp: 'PV', atk: 'Atq', def: 'Def', spa: 'AtqEsp', spd: 'DefEsp', spe: 'Vel'};
const MAX_STAT = 32;
const MAX_TOTAL = 66;

// ---------------------------------------------------------------- input helpers
function readInput(arg) {
  if (!arg) throw new Error('faltou o JSON (arquivo ou texto)');
  const txt = fs.existsSync(arg) ? fs.readFileSync(arg, 'utf8') : arg;
  return JSON.parse(txt);
}

function parseSP(sp) {
  // aceita "2/32/0/0/0/32" ou {hp:2, atk:32...}
  if (!sp) return {};
  if (typeof sp === 'string') {
    const p = sp.split('/').map(x => parseInt(x, 10) || 0);
    if (p.length !== 6) throw new Error(`SP inválido: ${sp} (use PV/Atq/Def/AtqEsp/DefEsp/Vel)`);
    return Object.fromEntries(STATS.map((s, i) => [s, p[i]]));
  }
  return sp;
}

function checkSP(sp, label) {
  let total = 0;
  for (const s of STATS) {
    const v = sp[s] || 0;
    if (v < 0 || v > MAX_STAT) throw new Error(`${label}: ${STAT_PT[s]} = ${v} (máx. ${MAX_STAT})`);
    total += v;
  }
  if (total > MAX_TOTAL) throw new Error(`${label}: total de SP = ${total} (máx. ${MAX_TOTAL})`);
}

const toId = s => String(s).toLowerCase().replace(/[^a-z0-9]/g, '');

const STATUS = {psn: 'psn', tox: 'tox', brn: 'brn', par: 'par', slp: 'slp', frz: 'frz',
  envenenado: 'psn', queimado: 'brn', paralisado: 'par'};

function makePokemon(set, label) {
  if (!set || !set.species) throw new Error(`${label}: falta "species"`);
  const sp = parseSP(set.sp);
  checkSP(sp, `${label} (${set.species})`);
  const opts = {
    item: set.item,
    ability: set.ability,
    nature: set.nature || 'Hardy',
    evs: sp,
    boosts: set.boosts || {},
    status: STATUS[set.status] || set.status || '',
  };
  if (set.abilityOn !== undefined) opts.abilityOn = set.abilityOn;
  if (set.alliesFainted !== undefined) opts.alliesFainted = set.alliesFainted;
  if (set.isDynamaxed) opts.isDynamaxed = true;
  if (!gen.species.get(toId(set.species))) throw new Error(`${label}: Pokémon desconhecido no Champions: ${set.species}`);
  if (set.item && !gen.items.get(toId(set.item))) throw new Error(`${label}: item desconhecido: ${set.item}`);
  if (set.ability && !gen.abilities.get(toId(set.ability))) throw new Error(`${label}: habilidade desconhecida: ${set.ability}`);
  const p = new C.Pokemon(gen, set.species, opts);
  if (set.hpPercent !== undefined) {
    p.originalCurHP = Math.max(1, Math.floor(p.maxHP() * set.hpPercent / 100));
  }
  return p;
}

const WEATHER = {sol: 'Sun', sun: 'Sun', chuva: 'Rain', rain: 'Rain', areia: 'Sand', sand: 'Sand',
  neve: 'Snow', snow: 'Snow'};
const TERRAIN = {grassy: 'Grassy', grama: 'Grassy', psychic: 'Psychic', psiquico: 'Psychic',
  electric: 'Electric', eletrico: 'Electric', misty: 'Misty', fada: 'Misty'};

function makeField(f) {
  f = f || {};
  const side = s => ({
    isHelpingHand: !!(s && s.helpingHand),
    isReflect: !!(s && s.reflect),
    isLightScreen: !!(s && s.lightScreen),
    isAuroraVeil: !!(s && s.auroraVeil),
    isFriendGuard: !!(s && s.friendGuard),
    isTailwind: !!(s && s.tailwind),
    isBattery: !!(s && s.battery),
    isPowerSpot: !!(s && s.powerSpot),
    isFlowerGift: !!(s && s.flowerGift),
  });
  return new C.Field({
    gameType: f.singles ? 'Singles' : 'Doubles',
    weather: WEATHER[(f.weather || '').toLowerCase()] || f.weather || undefined,
    terrain: TERRAIN[(f.terrain || '').toLowerCase()] || f.terrain || undefined,
    attackerSide: side(f.attackerSide),
    defenderSide: side(f.defenderSide),
  });
}

function makeMove(m, attacker) {
  if (typeof m === 'string') m = {name: m};
  const opts = {isCrit: !!m.crit};
  if (m.hits) opts.hits = m.hits;
  if (m.spread === false) opts.isSpread = false;
  if (!gen.moves.get(toId(m.name))) throw new Error(`Golpe desconhecido no Champions: ${m.name}`);
  return new C.Move(gen, m.name, opts);
}

function calc(atkSet, defSet, move, field) {
  const a = atkSet instanceof C.Pokemon ? atkSet : makePokemon(atkSet, 'atacante');
  const d = defSet instanceof C.Pokemon ? defSet : makePokemon(defSet, 'defensor');
  const r = C.calculate(gen, a, d, makeMove(move, a), makeField(field));
  return r;
}

function damageRange(r) {
  const dmg = r.damage;
  if (typeof dmg === 'number') return [dmg, dmg];
  if (Array.isArray(dmg) && Array.isArray(dmg[0])) {
    // multi-hit: soma por rolagem
    const lo = dmg.reduce((s, h) => s + Math.min(...h), 0);
    const hi = dmg.reduce((s, h) => s + Math.max(...h), 0);
    return [lo, hi];
  }
  return [Math.min(...dmg), Math.max(...dmg)];
}

function describe(r) {
  let desc;
  try {
    desc = r.desc();
  } catch (e) {
    desc = `${r.attacker.name} ${r.move.name} vs. ${r.defender.name}: sem dano`;
  }
  const [lo, hi] = damageRange(r);
  const hp = r.defender.maxHP();
  return {
    resumo: desc,
    dano: [lo, hi],
    pv_defensor: hp,
    porcentagem: [+(100 * lo / hp).toFixed(1), +(100 * hi / hp).toFixed(1)],
    rolagens: Array.isArray(r.damage) && !Array.isArray(r.damage[0]) ? r.damage : undefined,
  };
}

function statsOf(set) {
  const p = makePokemon(set, 'pokemon');
  return Object.fromEntries(STATS.map(s => [s, s === 'hp' ? p.maxHP() : p.rawStats[s]]));
}

// ---------------------------------------------------------------- dano
function cmdDano(input) {
  const list = Array.isArray(input) ? input : (input.calculos || [input]);
  const out = [];
  for (const c of list) {
    const r = calc(c.atacante || c.attacker, c.defensor || c.defender, c.golpe || c.move, c.campo || c.field);
    out.push(describe(r));
  }
  return out;
}

// ---------------------------------------------------------------- spread
function speedOf(set) {
  // velocidade real: atributo + Choice Scarf (outros modificadores via "mod"/"meu_mod")
  const p = makePokemon(set, 'velocidade');
  let v = p.rawStats.spe;
  if (toId(set.item || '') === 'choicescarf') v = Math.floor(v * 1.5);
  return v;
}

function speedTarget(goal) {
  let v;
  if (goal.velocidade !== undefined) {
    v = goal.velocidade;
  } else if (goal.pokemon) {
    v = speedOf(goal.pokemon);
    const mult = {tailwind: 2, scarf: 1.5, '+1': 1.5, '+2': 2, '-1': 2 / 3, electroweb: 2 / 3, icywind: 2 / 3,
      paralisia: 0.5}[goal.mod || ''] || 1;
    v = Math.floor(v * mult);
  } else {
    throw new Error('meta "passar" precisa de "velocidade" ou "pokemon"');
  }
  return v;
}

function cmdSpread(input) {
  const base = input.pokemon;
  if (!base) throw new Error('falta "pokemon"');
  const natures = input.naturezas || [base.nature || 'Hardy'];
  const metas = input.metas || [];
  const minimo = parseSP(input.minimo || {});
  const sobra = input.sobra_em || [];
  const sobraList = Array.isArray(sobra) ? sobra : [sobra];
  const resultados = [];

  for (const nature of natures) {
    const set = {...base, nature};
    const floor = Object.fromEntries(STATS.map(s => [s, minimo[s] || 0]));
    const notas = [];
    let possivel = true;

    // 1) velocidade: mínimo de Vel. que cumpre todas as metas de velocidade
    for (const g of metas.filter(m => m.tipo === 'passar' || m.tipo === 'ficar_abaixo')) {
      const alvo = speedTarget(g);
      let achou = null;
      if (g.tipo === 'passar') {
        for (let v = floor.spe; v <= MAX_STAT; v++) {
          const mult = g.meu_mod ? ({tailwind: 2, scarf: 1.5, '+1': 1.5}[g.meu_mod] || 1) : 1;
          if (Math.floor(speedOf({...set, sp: {spe: v}}) * mult) > alvo) { achou = v; break; }
        }
        if (achou === null) { possivel = false; notas.push(`não passa ${alvo} de Vel. nem com 32 SP`); }
        else { floor.spe = Math.max(floor.spe, achou); notas.push(`passa ${alvo} de Vel. com ${achou} SP`); }
      } else {
        // ficar abaixo (Trick Room): Vel. máxima permitida
        if (speedOf({...set, sp: {spe: floor.spe}}) >= alvo) {
          possivel = false; notas.push(`fica acima de ${alvo} mesmo com ${floor.spe} SP`);
        } else notas.push(`fica abaixo de ${alvo} de Vel.`);
      }
    }

    // 2) ofensivas: mínimo de Atq/AtqEsp para cada KO
    for (const g of metas.filter(m => m.tipo === 'nocautear')) {
      const mv = makeMove(g.golpe, null);
      const stat = mv.category === 'Special' ? 'spa' : 'atk';
      const nHits = g.golpes || 1;
      const chanceMin = g.chance_min === undefined ? 1 : g.chance_min; // 1 = garantido
      let achou = null;
      for (let v = floor[stat]; v <= MAX_STAT; v++) {
        const sp = {...floor, [stat]: v};
        const r = calc({...set, sp}, g.defensor, g.golpe, g.campo);
        const [lo, hi] = damageRange(r);
        const hp = r.defender.maxHP() * (g.defensor.hpPercent || 100) / 100;
        const rolls = Array.isArray(r.damage) && !Array.isArray(r.damage[0]) ? r.damage : [lo, hi];
        const ok = rolls.filter(x => x * nHits >= hp).length / rolls.length;
        if (ok >= chanceMin) { achou = v; break; }
      }
      const alvo = `${g.defensor.species} (${g.golpe.name || g.golpe}${nHits > 1 ? ` x${nHits}` : ''})`;
      if (achou === null) { possivel = false; notas.push(`não nocauteia ${alvo} nem com 32 SP`); }
      else { floor[stat] = Math.max(floor[stat], achou); notas.push(`nocauteia ${alvo} com ${achou} SP em ${STAT_PT[stat]}`); }
    }

    // 3) defensivas: menor soma PV+Def+DefEsp que aguenta todos os golpes
    const defGoals = metas.filter(m => m.tipo === 'aguentar');
    let melhor = null;
    const usedBySpeedAtk = STATS.filter(s => !['hp', 'def', 'spd'].includes(s)).reduce((t, s) => t + floor[s], 0);
    if (defGoals.length) {
      const needDef = defGoals.some(g => { const m = makeMove(g.golpe, null); return m.category === 'Physical' || ['Psyshock', 'Psystrike', 'Secret Sword'].includes(m.name); });
      const needSpd = defGoals.some(g => makeMove(g.golpe, null).category === 'Special');
      const maxBudget = MAX_TOTAL - usedBySpeedAtk;
      const survives = sp => defGoals.every(g => {
        const r = calc(g.atacante, {...set, sp}, g.golpe, g.campo);
        const [, hi] = damageRange(r);
        const nHits = g.golpes || 1;
        const hp = r.defender.maxHP() * ((set.hpPercent || 100) / 100);
        const margem = g.permitir_rolagens || 0; // quantas das 16 rolagens podem nocautear
        if (margem && Array.isArray(r.damage) && !Array.isArray(r.damage[0])) {
          return r.damage.filter(x => x * nHits >= hp).length <= margem;
        }
        return hi * nHits < hp;
      });
      for (let hp = floor.hp; hp <= MAX_STAT; hp++) {
        for (let df = floor.def; df <= (needDef ? MAX_STAT : floor.def); df++) {
          if (melhor && hp + df > melhor.total) break;
          for (let sd = floor.spd; sd <= (needSpd ? MAX_STAT : floor.spd); sd++) {
            const total = hp + df + sd;
            if (total > maxBudget || (melhor && total >= melhor.total)) break;
            const sp = {...floor, hp, def: df, spd: sd};
            if (survives(sp)) { melhor = {hp, def: df, spd: sd, total}; break; }
          }
        }
      }
      if (!melhor) { possivel = false; notas.push('não aguenta todos os golpes pedidos com os SP disponíveis'); }
      else { Object.assign(floor, {hp: melhor.hp, def: melhor.def, spd: melhor.spd}); }
    }

    // 4) sobra
    let usado = STATS.reduce((t, s) => t + floor[s], 0);
    if (usado > MAX_TOTAL) { possivel = false; notas.push(`as metas juntas pedem ${usado} SP (máx. 66)`); }
    const final = {...floor};
    let resto = MAX_TOTAL - usado;
    for (const s of sobraList) {
      if (resto <= 0) break;
      const add = Math.min(MAX_STAT - final[s], resto);
      final[s] += add; resto -= add;
    }

    // verificação final com o spread completo
    const checagem = [];
    if (possivel) {
      for (const g of defGoals) {
        const r = calc(g.atacante, {...set, sp: final}, g.golpe, g.campo);
        checagem.push({meta: 'aguentar', ...describe(r)});
      }
      for (const g of metas.filter(m => m.tipo === 'nocautear')) {
        const r = calc({...set, sp: final}, g.defensor, g.golpe, g.campo);
        checagem.push({meta: 'nocautear', ...describe(r)});
      }
    }
    resultados.push({
      natureza: nature,
      possivel,
      sp: STATS.map(s => final[s]).join('/'),
      sp_minimo_das_metas: STATS.map(s => floor[s]).join('/'),
      sp_sobrando: resto,
      atributos: possivel ? statsOf({...set, sp: final}) : undefined,
      notas,
      checagem,
    });
  }
  resultados.sort((a, b) => (b.possivel - a.possivel));
  return resultados;
}

// ---------------------------------------------------------------- main
function main() {
  const [cmd, arg] = process.argv.slice(2);
  try {
    let out;
    if (cmd === 'dano') out = cmdDano(readInput(arg));
    else if (cmd === 'spread') out = cmdSpread(readInput(arg));
    else if (cmd === 'stats') out = statsOf(readInput(arg));
    else {
      console.log('Uso: node calc/calc.js <dano|spread|stats> <arquivo.json | json>. Veja calc/README.md');
      process.exit(1);
    }
    console.log(JSON.stringify(out, null, 2));
  } catch (e) {
    console.error('Erro: ' + e.message);
    process.exit(1);
  }
}

if (require.main === module) main();
module.exports = {cmdDano, cmdSpread, statsOf, calc, describe, damageRange};
