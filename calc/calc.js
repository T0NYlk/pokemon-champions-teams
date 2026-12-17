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
 *   node calc/calc.js checar "Incineroar: Knock Off, Fake Out"   (aprende? habilidade/item valem?)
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

// ---------------------------------------------------------------- legalidade (dados do repositório)
// O motor conhece todos os Pokémon, golpes e habilidades do Champions, mas não sabe quem aprende o quê
// nem o que vale na regulação atual. Isso vem de data/json (gerado do Showdown toda segunda).
let LEGAL = null;
function legal() {
  if (LEGAL) return LEGAL;
  const dir = path.join(__dirname, '..', 'data', 'json');
  const poke = JSON.parse(fs.readFileSync(path.join(dir, 'pokemon.json'), 'utf8'));
  const items = JSON.parse(fs.readFileSync(path.join(dir, 'items.json'), 'utf8'));
  const forms = new Map();
  for (const sp of poke.pokemon) {
    const naoMega = sp.forms.filter(f => !f.is_mega);
    const golpesDaEspecie = new Set(naoMega.flatMap(f => f.learnset));
    const habBase = new Set(naoMega.flatMap(f => f.abilities.map(a => toId(a.name))));
    for (const f of sp.forms) {
      const learn = new Set(f.learnset.length ? f.learnset : golpesDaEspecie);
      const hab = new Set(f.abilities.map(a => toId(a.name)));
      if (f.is_mega) habBase.forEach(h => hab.add(h)); // aceita a habilidade de antes de Mega Evoluir
      forms.set(toId(f.name), {nome: f.name, learn, hab, habNomes: f.abilities.map(a => a.name)});
    }
  }
  LEGAL = {forms, items: new Set(Object.keys(items)), regulacao: poke.regulation};
  return LEGAL;
}

function acharForma(nome) {
  const L = legal();
  const k = toId(nome);
  if (L.forms.has(k)) return L.forms.get(k);
  // formas só cosméticas (ex.: Tatsugiri-Droopy) -> espécie base
  const base = String(nome).includes('-') ? toId(String(nome).replace(/-[^-]*$/, '')) : null;
  return base && L.forms.has(base) ? L.forms.get(base) : null;
}

// Devolve a lista de avisos (vazia se o set é legal). Não bloqueia o cálculo: contas hipotéticas continuam possíveis.
function avisosDoSet(set, golpes, label) {
  if (!set || !set.species) return [];
  let L;
  try { L = legal(); } catch (e) { return []; }
  const f = acharForma(set.species);
  const quem = label ? `${label} ${set.species}` : set.species;
  if (!f) return [`${quem} não é legal na Reg ${L.regulacao}`];
  const av = [];
  for (const g of golpes || []) {
    const nome = typeof g === 'string' ? g : g && g.name;
    if (nome && !f.learn.has(toId(nome))) av.push(`${quem} NÃO aprende ${nome} no Champions`);
  }
  if (set.ability && !f.hab.has(toId(set.ability))) {
    av.push(`${quem} não tem a habilidade ${set.ability} (tem: ${f.habNomes.join(', ')})`);
  }
  if (set.item && !L.items.has(toId(set.item))) av.push(`o item ${set.item} não existe na Reg ${L.regulacao}`);
  return av;
}

// Lê um time no formato de texto do Showdown (export do Showdown, PokéSynergy, Pikalytics...):
//   Apelido (Espécie) (M) @ Item / Ability: X / EVs: 2 HP / 32 Atk ... / Adamant Nature / - Golpe
function lerPaste(txt) {
  const sets = [];
  for (const bloco of String(txt).replace(/\r/g, '').split(/\n\s*\n/)) {
    const linhas = bloco.split('\n').map(l => l.trim()).filter(Boolean);
    if (!linhas.length) continue;
    let [cab, item] = linhas[0].split(' @ ');
    cab = cab.replace(/\s*\((M|F)\)\s*$/, '').trim();
    const m = cab.match(/\(([^()]+)\)\s*$/);
    const set = {species: m ? m[1].trim() : cab, golpes: []};
    if (item) set.item = item.trim();
    for (const l of linhas.slice(1)) {
      if (/^ability:/i.test(l)) set.ability = l.replace(/^ability:\s*/i, '');
      else if (/^(evs|sps?):/i.test(l)) {
        const sp = Object.fromEntries(STATS.map(x => [x, 0]));
        const nomes = {hp: 'hp', atk: 'atk', def: 'def', spa: 'spa', spd: 'spd', spe: 'spe'};
        for (const parte of l.replace(/^[a-z]+:\s*/i, '').split('/')) {
          const [v, st] = parte.trim().split(/\s+/);
          const k = nomes[toId(st || '')];
          if (k) sp[k] = parseInt(v, 10) || 0;
        }
        set.sp = sp;
      } else if (/ nature$/i.test(l)) set.nature = l.replace(/ nature$/i, '');
      else if (l.startsWith('-')) set.golpes.push(l.replace(/^-\s*/, '').split(' / ')[0].replace(/\s*\[[^\]]*\]$/, '').trim());
    }
    sets.push(set);
  }
  return sets;
}

function avisosDeSP(set) {
  if (!set.sp) return [];
  const sp = parseSP(set.sp);
  const total = STATS.reduce((a, x) => a + (sp[x] || 0), 0);
  const maior = Math.max(...STATS.map(x => sp[x] || 0));
  if (total > MAX_TOTAL && maior > MAX_STAT) {
    return [`${set.species}: ${total} pontos, parece EV de Scarlet/Violet (até 252/508); no Champions são SP: máx. ${MAX_STAT} por atributo e ${MAX_TOTAL} no total`];
  }
  const av = [];
  if (maior > MAX_STAT) av.push(`${set.species}: SP acima de ${MAX_STAT} em algum atributo`);
  if (total > MAX_TOTAL) av.push(`${set.species}: ${total} SP no total (máx. ${MAX_TOTAL})`);
  return av;
}

function cmdChecar(input) {
  // aceita "Incineroar: Knock Off, Fake Out", {species, golpes, ability, item}, uma lista deles
  // ou um time colado no formato do Showdown
  const ehPaste = typeof input === 'string' && /\n\s*-\s|\n\s*ability:/i.test(input);
  const list = ehPaste ? lerPaste(input)
    : typeof input === 'string' ? input.split(';').map(x => x.trim()).filter(Boolean) : (Array.isArray(input) ? input : [input]);
  const res = list.map(x => {
    let set = x;
    if (typeof x === 'string') {
      const [sp, resto] = x.split(':');
      set = {species: sp.trim(), golpes: (resto || '').split(',').map(g => g.trim()).filter(Boolean)};
    }
    const golpes = set.golpes || set.moves || [];
    const f = acharForma(set.species);
    const out = {pokemon: set.species, legal_na_regulacao: !!f};
    if (f && golpes.length) out.golpes = Object.fromEntries(golpes.map(g => [g, f.learn.has(toId(g)) ? 'aprende' : 'NÃO aprende']));
    const av = [...avisosDoSet(set, golpes), ...avisosDeSP(set)];
    out.ok = av.length === 0;
    if (av.length) out.avisos = av;
    return out;
  });
  if (list.length > 1) {
    const esp = list.map(x => toId(typeof x === 'string' ? x.split(':')[0] : x.species).replace(/mega[xy]?$/, ''));
    const itens = list.map(x => typeof x === 'object' && x.item ? toId(x.item) : null).filter(Boolean);
    const clausulas = [];
    if (new Set(esp).size !== esp.length) clausulas.push('Species Clause: espécie repetida no time');
    if (new Set(itens).size !== itens.length) clausulas.push('Item Clause: item repetido no time');
    if (clausulas.length) res.push({time: true, ok: false, avisos: clausulas});
  }
  return res;
}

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

// ---------------------------------------------------------------- formas (normal x Mega)
function speciesName(name) {
  const s = gen.species.get(toId(name));
  return s ? s.name : name;
}

function isMega(name) {
  return /-Mega(-[XYZ])?$/.test(speciesName(name));
}

function otherForm(name) {
  // Mega -> forma normal; forma normal -> Mega (se existir)
  const n = speciesName(name);
  if (isMega(n)) return n.replace(/-Mega(-[XYZ])?$/, '');
  const megas = ['-Mega', '-Mega-X', '-Mega-Y', '-Mega-Z'].map(s => n + s).filter(x => gen.species.get(toId(x)));
  return megas.length === 1 ? megas[0] : (megas.length ? megas : null);
}

function formLabel(name) {
  const n = speciesName(name);
  if (isMega(n)) return `${n} (forma Mega)`;
  return otherForm(n) ? `${n} (forma normal, NÃO Mega)` : n;
}

// ---------------------------------------------------------------- condições
const SIDE_PT = {
  helpingHand: 'Helping Hand', reflect: 'Reflect', lightScreen: 'Light Screen', auroraVeil: 'Aurora Veil',
  friendGuard: 'Friend Guard', tailwind: 'Tailwind', battery: 'Battery', powerSpot: 'Power Spot', flowerGift: 'Flower Gift',
};

function boostText(b) {
  return Object.entries(b || {}).filter(([, v]) => v).map(([k, v]) => `${v > 0 ? '+' : ''}${v} ${STAT_PT[k] || k}`).join(', ');
}

function conditions(c) {
  const a = c.atacante || c.attacker, d = c.defensor || c.defender, f = c.campo || c.field || {};
  const m = typeof (c.golpe || c.move) === 'string' ? {name: c.golpe || c.move} : (c.golpe || c.move);
  const situ = []; // condições que podem não estar presentes na partida
  if (f.weather) situ.push(`clima: ${f.weather}`);
  if (f.terrain) situ.push(`terreno: ${f.terrain}`);
  for (const [k, lbl] of Object.entries(SIDE_PT)) {
    if (f.attackerSide && f.attackerSide[k]) situ.push(`${lbl} do lado do atacante`);
    if (f.defenderSide && f.defenderSide[k]) situ.push(`${lbl} do lado do defensor`);
  }
  if (boostText(a.boosts)) situ.push(`atacante com ${boostText(a.boosts)}`);
  if (boostText(d.boosts)) situ.push(`defensor com ${boostText(d.boosts)}`);
  if (m.crit) situ.push('crítico');
  if (a.status) situ.push(`atacante com status ${a.status}`);
  if (d.status) situ.push(`defensor com status ${d.status}`);
  if (d.hpPercent !== undefined && d.hpPercent < 100) situ.push(`defensor com ${d.hpPercent}% de PV`);
  const fixo = [
    `atacante: ${formLabel(a.species)}${a.item ? ` @ ${a.item}` : ' sem item'}`,
    `defensor: ${formLabel(d.species)}${d.item ? ` @ ${d.item}` : ' sem item'}`,
    f.singles ? 'Singles' : 'Doubles',
  ];
  return {situ, fixo};
}

function stripSituational(c) {
  const a = {...(c.atacante || c.attacker)}, d = {...(c.defensor || c.defender)};
  delete a.boosts; delete d.boosts; delete d.hpPercent;
  const f = c.campo || c.field || {};
  const m = typeof (c.golpe || c.move) === 'string' ? c.golpe || c.move : {...(c.golpe || c.move), crit: false};
  return {atacante: a, defensor: d, golpe: m, campo: {singles: f.singles}};
}

function koText(x) {
  const m = /--\s*(.*)$/.exec(x.resumo || '');
  return `${x.porcentagem[0]}–${x.porcentagem[1]}%${m ? ` (${m[1]})` : ''}`;
}

// ---------------------------------------------------------------- dano
function cmdDano(input) {
  const list = Array.isArray(input) ? input : (input.calculos || [input]);
  const out = [];
  for (const c of list) {
    const r = calc(c.atacante || c.attacker, c.defensor || c.defender, c.golpe || c.move, c.campo || c.field);
    const res = describe(r);
    const {situ, fixo} = conditions(c);
    res.condicoes = [...fixo, ...situ];
    // sem as condições situacionais (Veil, telas, boosts, clima, terreno, Helping Hand...)
    if (situ.length) {
      const base = describe(calc(...Object.values(stripSituational(c))));
      res.sem_condicoes = {resumo: base.resumo, porcentagem: base.porcentagem};
    }
    // a outra forma do defensor (normal x Mega)
    const d = c.defensor || c.defender;
    const alt = otherForm(d.species);
    if (alt && !Array.isArray(alt)) {
      try {
        const altRes = describe(calc(c.atacante || c.attacker, {...d, species: alt, ability: undefined, item: undefined},
          c.golpe || c.move, c.campo || c.field));
        res.outra_forma_defensor = {forma: formLabel(alt), resumo: altRes.resumo, porcentagem: altRes.porcentagem};
      } catch (e) { /* forma sem dados */ }
    }
    // frase pronta para o documento, com as condições
    let txt = `${koText(res)} — condições: ${res.condicoes.join('; ')}.`;
    if (res.sem_condicoes) txt += ` SEM ${situ.join(', ')}: ${koText(res.sem_condicoes)}.`;
    if (res.outra_forma_defensor) txt += ` Contra ${res.outra_forma_defensor.forma}: ${koText(res.outra_forma_defensor)}.`;
    const atk = c.atacante || c.attacker;
    const mv = c.golpe || c.move;
    const avisos = [...avisosDoSet(atk, [typeof mv === 'string' ? mv : mv && mv.name], 'atacante'),
      ...avisosDoSet(d, [], 'defensor')];
    if (avisos.length) {
      res.avisos = avisos;
      txt = `⚠️ SET ILEGAL: ${avisos.join('; ')}. ` + txt;
    }
    res.texto_para_o_time = txt;
    out.push(res);
  }
  return out;
}

// ---------------------------------------------------------------- contra o meta
function metaSets(top) {
  const p = path.join(__dirname, '..', 'meta', 'meta-sets.json');
  if (!fs.existsSync(p)) throw new Error('meta/meta-sets.json não encontrado (rode scripts/build_meta.py)');
  const d = JSON.parse(fs.readFileSync(p, 'utf8'));
  // os N mais usados dos dados reais + todos os sets assumidos (Pokémon novos sem estatística ainda)
  const reais = d.sets.filter(s => !/^assumido|^manual/.test(s.fonte || ''));
  const assumidos = d.sets.filter(s => /^assumido|^manual/.test(s.fonte || ''));
  return {info: d, sets: [...reais.slice(0, top || 70), ...assumidos]};
}

function metaSetToPokemon(s) {
  const set = {species: s.species, nature: s.nature, sp: s.sp, ability: s.ability || undefined};
  if (s.item && gen.items.get(toId(s.item))) set.item = s.item;
  return set;
}

function faixa(lo, hi) {
  if (lo === 0 && hi === 0) return 'imune ou sem dano';
  if (lo >= 100) return 'OHKO garantido';
  if (hi >= 100) return 'OHKO possível';
  if (lo * 2 >= 100) return '2HKO garantido';
  if (hi * 2 >= 100) return '2HKO possível';
  if (hi * 3 >= 100) return '3HKO';
  return '4HKO ou mais';
}
const ORDEM_FAIXAS = ['OHKO garantido', 'OHKO possível', '2HKO garantido', '2HKO possível', '3HKO', '4HKO ou mais',
  'imune ou sem dano'];

function cmdMeta(input) {
  const modo = input.modo || 'defesa';
  const {info, sets} = metaSets(input.top);
  const eu = input.pokemon;
  makePokemon(eu, 'pokemon');
  const grupos = Object.fromEntries(ORDEM_FAIXAS.map(f => [f, []]));
  const sugestoes = [];
  const erros = [];
  for (const s of sets) {
    const outro = metaSetToPokemon(s);
    if (modo === 'ataque') {
      const golpes = [].concat(input.golpe || input.golpes);
      for (const g of golpes) {
        try {
          const r = describe(calc(eu, outro, g, input.campo));
          const [lo, hi] = r.porcentagem;
          const f = faixa(lo, hi);
          grupos[f].push({alvo: `${s.species} (${s.nature} ${s.sp}${outro.item ? ' @ ' + outro.item : ''})`, golpe: g,
            porcentagem: r.porcentagem, uso: s.uso, fonte: s.fonte});
          if (f === 'OHKO possível' || (f === '2HKO garantido' && lo >= 80)) {
            sugestoes.push({tipo: 'nocautear', defensor: outro, golpe: g, campo: input.campo || {},
              motivo: `${s.species}: ${lo}–${hi}% hoje`});
          }
        } catch (e) { erros.push(`${s.species}/${g}: ${e.message}`); }
      }
    } else {
      let pior = null;
      for (const g of (s.golpes_de_ataque || [])) {
        try {
          const r = describe(calc(outro, eu, g, input.campo));
          if (!pior || r.porcentagem[1] > pior.porcentagem[1]) pior = {...r, golpe: g};
        } catch (e) { erros.push(`${s.species}/${g}: ${e.message}`); }
      }
      if (!pior) continue;
      const [lo, hi] = pior.porcentagem;
      const f = faixa(lo, hi);
      grupos[f].push({ameaca: `${s.species} (${s.nature} ${s.sp}${outro.item ? ' @ ' + outro.item : ''})`,
        pior_golpe: pior.golpe, porcentagem: pior.porcentagem, uso: s.uso, fonte: s.fonte});
      // "quase aguenta": bons alvos para o otimizador de spread
      if ((f === 'OHKO possível') || (f === 'OHKO garantido' && lo < 115) || (f === '2HKO garantido' && lo < 60)) {
        sugestoes.push({tipo: 'aguentar', atacante: outro, golpe: pior.golpe, campo: input.campo || {},
          golpes: f.startsWith('2HKO') ? 2 : 1, motivo: `${s.species} ${pior.golpe}: ${lo}–${hi}% hoje`});
      }
    }
  }
  const resumo = Object.fromEntries(ORDEM_FAIXAS.map(f => [f, grupos[f].length]).filter(([, n]) => n));
  return {
    modo, pokemon: `${formLabel(eu.species)} (${eu.nature || 'Hardy'} ${typeof eu.sp === 'string' ? eu.sp : JSON.stringify(eu.sp || {})})`,
    base_do_meta: `${sets.length} sets de meta/meta-sets.json (${info.formato}, ${info.mes})` +
      (info.aviso ? ' — ATENÇÃO: ' + info.aviso : ''),
    resumo, grupos,
    metas_sugeridas_para_spread: sugestoes.slice(0, 12),
    erros: erros.length ? erros : undefined,
  };
}

// ---------------------------------------------------------------- núcleos do meta contra o seu time
function cmdNucleos(input) {
  const file = path.join(__dirname, '..', 'meta', 'nucleos.json');
  if (!fs.existsSync(file)) throw new Error('meta/nucleos.json não encontrado');
  const dados = JSON.parse(fs.readFileSync(file, 'utf8'));
  const {sets} = metaSets(999);
  const byName = Object.fromEntries(sets.map(s => [toId(s.species), s]));
  const time = input.time || [];
  if (!time.length) throw new Error('falta "time": lista de sets com "golpes" (ou "moves")');
  time.forEach(p => makePokemon(p, 'time'));
  const golpesDe = p => p.golpes || p.moves || [];
  const grupos = [...(dados.nucleos || []).map(g => ({...g, tipo: 'núcleo'})), ...(dados.leads || []).map(g => ({...g, tipo: 'lead'}))];
  const erros = [];
  const cache = {};
  function avaliar(nome) {
    if (cache[nome]) return cache[nome];
    const meta = byName[toId(nome)];
    if (!meta) return (cache[nome] = {ameaca: nome, erro: 'sem set em meta/meta-sets.json'});
    const inimigo = metaSetToPokemon(meta);
    const ataques = [];
    for (const p of time) {
      for (const g of golpesDe(p)) {
        try {
          const r = describe(calc(p, inimigo, g, input.campo));
          if (r.porcentagem[1] > 0) ataques.push({quem: p.species, golpe: g, porcentagem: r.porcentagem, faixa: faixa(...r.porcentagem)});
        } catch (e) { erros.push(`${p.species}/${g}: ${e.message}`); }
      }
    }
    ataques.sort((a, b) => b.porcentagem[0] - a.porcentagem[0]);
    const perigo = [];
    for (const p of time) {
      let pior = null;
      for (const g of (meta.golpes_de_ataque || [])) {
        try {
          const r = describe(calc(inimigo, p, g, input.campo));
          if (!pior || r.porcentagem[1] > pior.porcentagem[1]) pior = {golpe: g, porcentagem: r.porcentagem};
        } catch (e) { erros.push(`${nome}/${g}: ${e.message}`); }
      }
      if (pior && pior.porcentagem[1] >= 100) {
        perigo.push({seu: p.species, golpe: pior.golpe, porcentagem: pior.porcentagem, faixa: faixa(...pior.porcentagem)});
      }
    }
    const melhores = ataques.filter(a => a.porcentagem[1] >= 50).slice(0, 4);
    return (cache[nome] = {
      ameaca: `${meta.species} (${meta.nature} ${meta.sp}${inimigo.item ? ' @ ' + inimigo.item : ''})`,
      fonte_do_set: meta.fonte,
      resposta: melhores.length ? melhores : ataques.slice(0, 2),
      tem_ohko_garantido: ataques.some(a => a.porcentagem[0] >= 100),
      derruba_do_seu_time: perigo,
    });
  }
  const saida = grupos.map(g => ({
    tipo: g.tipo, nome: g.nome, uso: g.uso, vitoria: g.vitoria, partidas: g.partidas, fonte: g.fonte,
    membros: g.membros.map(avaliar),
  }));
  const semResposta = [...new Set(saida.flatMap(g => g.membros).filter(m => !m.erro && !m.tem_ohko_garantido).map(m => m.ameaca.split(' (')[0]))];
  return {
    fontes: dados.fontes, aviso: dados.aviso, prioridade_de_resposta: dados.prioridade_de_resposta,
    sem_ohko_garantido: semResposta,
    nota: 'Só compara dano (sem ordem de ação, velocidade, Fake Out, Protect ou Follow Me). Use para achar buracos.',
    grupos: saida, erros: erros.length ? erros : undefined,
  };
}

// ---------------------------------------------------------------- respostas (counter picks) a uma ameaça
// Para cada set do meta: o melhor golpe dele contra a ameaça e o pior golpe da ameaça contra ele.
// "Ganha no 1x1 de dano" quando derruba antes de ser derrubado (conta quem é mais rápido).
function cmdRespostas(input) {
  if (typeof input === 'string') input = {ameaca: input};
  const {info, sets} = metaSets(input.top || 999);
  let alvoSet = input.set;
  let alvoMeta = null;
  if (!alvoSet) {
    alvoMeta = sets.find(s => toId(s.species) === toId(input.ameaca));
    if (!alvoMeta) throw new Error(`${input.ameaca} não tem set em meta/meta-sets.json; passe "set" com species, nature, sp, item e golpes`);
    alvoSet = metaSetToPokemon(alvoMeta);
  }
  makePokemon(alvoSet, 'ameaca');
  const golpesAlvo = alvoSet.golpes || (alvoMeta && alvoMeta.golpes_de_ataque) || [];
  const velAlvo = speedOf(alvoSet);
  const out = [];
  const erros = [];
  for (const s of sets) {
    if (toId(s.species) === toId(alvoSet.species)) continue;
    const eu = metaSetToPokemon(s);
    let ataque = null, defesa = null;
    for (const g of (s.golpes_de_ataque || [])) {
      try {
        const r = describe(calc(eu, alvoSet, g, input.campo));
        if (!ataque || r.porcentagem[0] > ataque.porcentagem[0]) ataque = {golpe: g, porcentagem: r.porcentagem};
      } catch (e) { erros.push(`${s.species}/${g}: ${e.message}`); }
    }
    for (const g of golpesAlvo) {
      try {
        const r = describe(calc(alvoSet, eu, g, input.campo));
        if (!defesa || r.porcentagem[1] > defesa.porcentagem[1]) defesa = {golpe: g, porcentagem: r.porcentagem};
      } catch (e) { erros.push(`${alvoSet.species}/${g}: ${e.message}`); }
    }
    if (!ataque || ataque.porcentagem[0] <= 0) continue;
    const hitsDou = Math.ceil(100 / ataque.porcentagem[0]);
    const hitsLevo = defesa && defesa.porcentagem[1] > 0 ? Math.ceil(100 / defesa.porcentagem[1]) : Infinity;
    const vel = speedOf(eu);
    const primeiro = vel > velAlvo ? 'ele' : vel < velAlvo ? 'ameaça' : 'empate';
    const ganha = hitsDou < hitsLevo || (hitsDou === hitsLevo && primeiro === 'ele');
    out.push({
      resposta: `${s.species} (${s.nature} ${s.sp}${eu.item ? ' @ ' + eu.item : ''})`, uso: s.uso,
      bate: `${ataque.golpe}: ${ataque.porcentagem[0]}–${ataque.porcentagem[1]}% (${faixa(...ataque.porcentagem)})`,
      apanha: defesa ? `${defesa.golpe}: ${defesa.porcentagem[0]}–${defesa.porcentagem[1]}% (${faixa(...defesa.porcentagem)})` : 'nada',
      _min: ataque.porcentagem[0],
      velocidade: `${vel} x ${velAlvo} (${primeiro === 'ele' ? 'age antes' : primeiro === 'ameaça' ? 'age depois' : 'empate'})`,
      ganha_no_1x1_de_dano: ganha, _ordem: [ganha ? 0 : 1, hitsDou, -(hitsLevo === Infinity ? 99 : hitsLevo), -(s.uso || 0)],
    });
  }
  out.sort((a, b) => { for (let i = 0; i < 4; i++) if (a._ordem[i] !== b._ordem[i]) return a._ordem[i] - b._ordem[i]; return 0; });
  const pressionam = out.filter(o => !o.ganha_no_1x1_de_dano && o._min >= 50).slice(0, 5);
  out.forEach(o => { delete o._ordem; delete o._min; });
  const n = input.quantos || 10;
  return {
    ameaca: `${formLabel(alvoSet.species)} (${alvoSet.nature || 'Hardy'} ${typeof alvoSet.sp === 'string' ? alvoSet.sp : JSON.stringify(alvoSet.sp || {})}${alvoSet.item ? ' @ ' + alvoSet.item : ''})`,
    velocidade: velAlvo,
    base_do_meta: `${sets.length} sets de meta/meta-sets.json (${info.formato}, ${info.mes})` + (info.aviso ? ' — ATENÇÃO: ' + info.aviso : ''),
    nota: 'Só dano e velocidade (sem Protect, Fake Out, Intimidate, redirecionamento ou o parceiro). Use para achar candidatos e confirme com dano.',
    respostas: out.filter(o => o.ganha_no_1x1_de_dano).slice(0, n),
    pressionam_mas_perdem_o_1x1: pressionam,
    erros: erros.length ? erros.slice(0, 10) : undefined,
  };
}

// ---------------------------------------------------------------- velocidade
function cmdVelocidade(input) {
  const list = Array.isArray(input) ? input : (input.pokemon ? [].concat(input.pokemon) : [input]);
  const out = [];
  for (const item of list) {
    const name = typeof item === 'string' ? item : item.species;
    const forms = [speciesName(name)];
    const alt = otherForm(name);
    if (alt) forms.push(...[].concat(alt));
    for (const sp of forms) {
      const v = (nat, s) => statsOf({species: sp, nature: nat, sp: {spe: s}}).spe;
      const max = v('Timid', 32);
      out.push({
        pokemon: formLabel(sp),
        base: gen.species.get(toId(sp)).baseStats.spe,
        'natureza -, 0 SP': v('Brave', 0),
        'neutra, 0 SP': v('Hardy', 0),
        'neutra, 32 SP': v('Hardy', 32),
        'natureza +, 32 SP (máximo)': max,
        'máximo com Choice Scarf': Math.floor(max * 1.5),
        'máximo no Tailwind': max * 2,
        'máximo após Icy Wind/Electroweb': Math.floor(max * 2 / 3),
      });
    }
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
  const avisos = [
    ...avisosDoSet(base, metas.filter(m => m.tipo === 'nocautear').map(m => m.golpe), 'seu'),
    ...metas.filter(m => m.tipo === 'aguentar').flatMap(m => avisosDoSet(m.atacante, [m.golpe], 'atacante')),
  ];
  if (avisos.length) return {avisos: [...new Set(avisos)], resultados};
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
    else if (cmd === 'meta') out = cmdMeta(readInput(arg));
    else if (cmd === 'nucleos') out = cmdNucleos(readInput(arg));
    else if (cmd === 'checar') {
      const txt = arg && fs.existsSync(arg) ? fs.readFileSync(arg, 'utf8') : (arg || '');
      out = cmdChecar(/^\s*[[{]/.test(txt) ? JSON.parse(txt) : txt);
    }
    else if (cmd === 'respostas') out = cmdRespostas(arg && !arg.trim().startsWith('{') && !fs.existsSync(arg) ? arg : readInput(arg));
    else if (cmd === 'velocidade') out = cmdVelocidade(arg && !arg.trim().startsWith('{') && !arg.trim().startsWith('[') && !fs.existsSync(arg) ? arg.split(',').map(s => s.trim()) : readInput(arg));
    else {
      console.log('Uso: node calc/calc.js <dano|spread|stats|velocidade|meta|nucleos|checar|respostas> <arquivo.json | json>. Veja calc/README.md');
      process.exit(1);
    }
    console.log(JSON.stringify(out, null, 2));
  } catch (e) {
    console.error('Erro: ' + e.message);
    process.exit(1);
  }
}

if (require.main === module) main();
module.exports = {cmdDano, cmdChecar, cmdRespostas, lerPaste, avisosDoSet, cmdSpread, cmdVelocidade, cmdMeta, cmdNucleos, statsOf, calc, describe, damageRange};
