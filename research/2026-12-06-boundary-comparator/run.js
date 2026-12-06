function challenge(s, excludeQ = false, compound = false, parity = null, excludeRepeat = true) {
  const groups = new Map();
  for (const line of s.split(/\r?\n/)) {
    const m = line.match(/^<(f(\d+)[rv]\d*)\.(\d+),[^>]*P0>\s*(.*)$/);
    if (!m || (parity !== null && Number(m[2]) % 2 !== parity)) continue;
    const tokens = m[4].replace(/<[%$]>/g, '').replace(/<![^>]*>/g, '!').replace(/<->/g, '.!.')
      .replace(/,/g, '.!.').split(/\./).map(w => /^[a-z]+$/.test(w) ? w : null);
    for (let i = 1; i < tokens.length; i++) {
      const previous = tokens[i - 1], next = tokens[i];
      if (!previous || !next || (excludeRepeat && previous === next) || (excludeQ && next[0] === 'q')) continue;
      const units = w => compound ? w.match(/c[tkpf]h|[cs]h|./g) : Array.from(w);
      const a = units(previous), b = units(next);
      const position = i === 1 ? 'first' : i === tokens.length - 1 ? 'last' : 'mid';
      const k = [m[1], position, a.length, b.length].join('|');
      if (!groups.has(k)) groups.set(k, []);
      groups.get(k).push([a.at(-1), b[0]]);
    }
  }
  const increment = (m, k) => m.set(k, (m.get(k) || 0) + 1);
  function score(shuffle, random) {
    const x = new Map(), y = new Map(), joint = new Map();
    let n = 0;
    for (let rows of groups.values()) {
      const rhs = rows.map(r => r[1]);
      if (shuffle) for (let i = rhs.length - 1; i > 0; i--) {
        const j = Math.floor(random() * (i + 1));
        [rhs[i], rhs[j]] = [rhs[j], rhs[i]];
      }
      for (let i = 0; i < rows.length; i++) {
        const a = rows[i][0], b = rhs[i];
        increment(x, a); increment(y, b); increment(joint, a + ':' + b); n++;
      }
    }
    let value = 0;
    for (let [pair, count] of joint) {
      const [a, b] = pair.split(':');
      value += count / n * Math.log2(count * n / (x.get(a) * y.get(b)));
    }
    return {n,value};
  }
  let seed = 20261206;
  function random() {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  }
  const {n, value} = score(false, random);
  const controls = Array.from({length: 99}, () => score(true, random).value);
  return {n, value, nullMean: controls.reduce((a,b) => a+b, 0) / controls.length, nullMax: Math.max(...controls)};
}

function encoded(lines, csv, seed) {
  function random() {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  }
  const glyphs = new Map(csv.trim().split(/\r?\n/).slice(1).map(x => x.split(',')));
  const singleGlyphs = new Set([...glyphs].filter(([key]) => key.startsWith('unigram_')).map(([,value]) => value));
  const types = Object.entries({alpha:20,beta1:8,beta2:8,beta3:8,gamma1:4,gamma2:4});
  const lookup = (state, card, letter) => {
    const value = glyphs.get([state, card, letter].join('_'));
    if (!value || !/^[a-z]+$/.test(value)) throw new Error('Unmapped or unexpected glyph: ' + state + ' ' + letter);
    return value;
  };
  const makeDeck = () => {
    const deck = types.flatMap(([label, count]) => Array(count).fill(label));
    for (let i = deck.length - 1; i > 0; i--) {
      const j = Math.floor(random() * (i + 1));
      [deck[i],deck[j]]=[deck[j],deck[i]];
    }
    return deck;
  };
  return lines.flatMap(line => {
    let deck = makeDeck();
    function draw() {
      if (!deck.length) deck = makeDeck();
      return deck.pop();
    }
    return line.trim().split(/\s+/).filter(Boolean).map(block => {
      if (block.length === 1) return lookup('unigram',draw(),block);
      if (block.length !== 2) throw new Error('Unexpected plain block: ' + block);
      for (let retry=0;retry<10000;retry++) {
        const word = lookup('prefix',draw(),block[0]) + lookup('suffix',draw(),block[1]);
        if (!singleGlyphs.has(word)) return word;
      }
      throw new Error('Bigram retries exhausted');
    });
  });
}
function applyLayout(tokens, counts) {
  let offset = 0;
  return counts.map((n,i) => {
    const words = tokens.slice(offset,offset+n);
    offset += n;
    if (words.length !== n) throw new Error('Input shorter than layout');
    return '<f' + (1+Math.floor(i/29)) + 'r.' + (1+i%29) + ',@P0> ' + words.join('.');
  }).join('\n');
}

function manuscriptLayout(s, maximum) {
  let total=0;
  const lines=[];
  for(const line of s.split(/\r?\n/)){
    const m=line.match(/^(<f\d+[rv]\d*\.\d+,[^>]*P0>)\s*(.*)$/);
    if(!m)continue;
    const tokens=m[2].replace(/<[%$]>/g,'').replace(/<![^>]*>/g,'!').replace(/<->/g,'.!.')
      .replace(/,/g,'.!.').split(/\./).map(w=>/^[a-z]+$/.test(w)?w:null);
    const n=tokens.filter(Boolean).length;
    if(total+n>maximum)break;
    total+=n;
    lines.push([m[1],tokens]);
  }
  return {total,lines};
}
function fillLayout(layout, replacement=null) {
  let index=0;
  if(replacement&&replacement.length<layout.total)throw new Error('Short replacement');
  return layout.lines.map(([prefix,tokens])=>prefix+' '+tokens.map(w=>w?(replacement?replacement[index++]:w):'!').join('.')).join('\n');
}

const fs = require('node:fs');
const args = process.argv.slice(2);
const allowRepeats = args.includes('--keep-repeats');
const [zl, it, timmRaw, csv, plainRaw] = args.filter(x => x !== '--keep-repeats').map(p => fs.readFileSync(p, 'utf8'));
const plain = plainRaw.split(/\r?\n/).slice(0, 2000);
const timmLines = timmRaw.split(/\r?\n/).filter(x => x.trim() && !x.startsWith('#')).map(x => x.trim().split(/\s+/));
const timm = timmLines.flat();
const counts = timmLines.map(x => x.length);
const seeds = [19, 20261206, 2706];
const ciphers = seeds.map(seed => encoded(plain, csv, seed));
const score = s => challenge(s, true, true, null, !allowRepeats);
function auditRoundTrip(cipher, originalSegments, tables, honorUnigramRejection) {
  const inverse = new Map(), prefix = [], suffix = [];
  function register(word, block) {
    if (!inverse.has(word)) inverse.set(word, new Set());
    inverse.get(word).add(block);
  }
  for (const [key, glyph] of tables.trim().split(/\r?\n/).slice(1).map(x => x.split(','))) {
    const [state, , letter] = key.split('_');
    if (!/^[a-z]$/.test(letter) || !/^[a-z]+$/.test(glyph)) throw Error('Invalid table entry');
    if (state === 'unigram') register(glyph, letter);
    else if (state === 'prefix') prefix.push([glyph, letter]);
    else if (state === 'suffix') suffix.push([glyph, letter]);
  }
  const unigramWords = new Set(inverse.keys());
  for (const [pg, pl] of prefix) for (const [sg, sl] of suffix) {
    if (!honorUnigramRejection || !unigramWords.has(pg+sg)) register(pg+sg, pl+sl);
  }
  const blocks = originalSegments.flatMap(x => x.trim().split(/\s+/).filter(Boolean));
  if (blocks.length !== cipher.length) throw Error('Mismatched block counts');
  const stats = {total: blocks.length, uniqueCorrect: 0, ambiguousIncludesCorrect: 0, absentOrWrong: 0};
  cipher.forEach((word, i) => {
    const possible = inverse.get(word);
    if (!possible || !possible.has(blocks[i])) stats.absentOrWrong++;
    else if (possible.size === 1) stats.uniqueCorrect++;
    else stats.ambiguousIncludesCorrect++;
  });
  return stats;
}
const recovery = ciphers.map((c, i) => ({seed:seeds[i], admissible:auditRoundTrip(c, plain, csv, true), relaxed:auditRoundTrip(c, plain, csv, false)}));
console.log(JSON.stringify({
  allowRepeats, recovery,
  wholeManuscript: [zl,it].map(score),
  matchedScaffolds: [zl,it].map(s => {
    const layout = manuscriptLayout(s, timm.length);
    return {
      total: layout.total, lines: layout.lines.length, last: layout.lines.at(-1)[0],
      manuscript: score(fillLayout(layout)), timm: score(fillLayout(layout,timm)),
      naibbe: ciphers.map(t => score(fillLayout(layout,t)))
    };
  }),
  timmNativeAndCipherOnTimmLayout: {
    timm: score(applyLayout(timm,counts)), tLines: counts.length, tTokens: timm.length,
    naibbe: ciphers.map((t,i) => ({seed:seeds[i],stats:score(applyLayout(t,counts))}))
  }
}, null, 2));

