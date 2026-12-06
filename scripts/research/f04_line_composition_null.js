#!/usr/bin/env node
'use strict';
const fs = require('node:fs');

function analyze(source, iterations = 1999, seed = 20261206) {
  const lines = [];
  let previousP0 = null;
  const within = [];
  const between = [];
  for (const rawLine of source.split(/\r?\n/)) {
    const match = rawLine.match(/^<(f\d+[rv]\d*)\.(\d+),([^>]*)>\s*(.*)$/);
    if (!match || !match[3].includes('P0')) continue;
    const body = match[4];
    const slots = body
      .replace(/<[%$]>/g, '')
      .replace(/<![^>]*>/g, '!')
      .replace(/<->/g, '.!.')
      .split(/[.,]/)
      .map(token => /^[a-z]+$/.test(token) ? token.length : null);
    const row = {
      page: match[1], locus: Number(match[2]), type: match[3], body,
      slots, hasEnd: body.includes('<$>'),
    };
    const rowIndex = lines.length;
    lines.push(row);
    for (let i = 1; i < slots.length; i++) {
      if (slots[i - 1] !== null && slots[i] !== null) within.push([rowIndex, i - 1, rowIndex, i]);
    }
    if (previousP0 && previousP0.page === row.page && previousP0.locus + 1 === row.locus &&
        !previousP0.hasEnd && !row.body.includes('<%>') && row.type.includes('+P0') &&
        previousP0.slots.at(-1) !== null && row.slots[0] !== null) {
      between.push([rowIndex - 1, previousP0.slots.length - 1, rowIndex, 0]);
    }
    previousP0 = row;
  }
  function pearson(pairs, values) {
    let n = 0, sx = 0, sy = 0, sxx = 0, syy = 0, sxy = 0;
    for (const [a, i, b, j] of pairs) {
      const x = values[a][i], y = values[b][j];
      n++; sx += x; sy += y; sxx += x*x; syy += y*y; sxy += x*y;
    }
    const numerator = n*sxy - sx*sy;
    const denominator = Math.sqrt((n*sxx-sx*sx)*(n*syy-sy*sy));
    return { n, r: numerator / denominator };
  }
  const observedValues = lines.map(row => row.slots.slice());
  const observedWithin = pearson(within, observedValues);
  const observedBetween = pearson(between, observedValues);
  const observedDelta = observedWithin.r - observedBetween.r;
  const movableLines = lines.filter(row => row.slots.filter(x => x !== null).length > 1).length;
  const rand = () => {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    return seed / 4294967296;
  };
  const nullDeltas = [];
  let exceedDelta = 0;
  for (let draw = 0; draw < iterations; draw++) {
    const values = lines.map(row => row.slots.slice());
    for (const row of values) {
      const positions = [];
      for (let i = 0; i < row.length; i++) if (row[i] !== null) positions.push(i);
      const shuffled = positions.map(i => row[i]);
      for (let i = shuffled.length - 1; i > 0; i--) {
        const j = Math.floor(rand() * (i + 1));
        [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
      }
      positions.forEach((position, i) => { row[position] = shuffled[i]; });
    }
    const delta = pearson(within, values).r - pearson(between, values).r;
    nullDeltas.push(delta);
    if (delta >= observedDelta) exceedDelta++;
  }
  const sorted = nullDeltas.slice().sort((a,b) => a-b);
  return {
    corpus: 'ZL3b, strict lowercase ASCII token lengths; P0-tagged records',
    iterations, seed_initial: 20261206,
    lines: lines.length, within_pairs: observedWithin.n, between_pairs: observedBetween.n,
    movable_lines: movableLines,
    observed: { within_r: observedWithin.r, between_r: observedBetween.r, delta: observedDelta },
    line_composition_null: {
      mean_delta: nullDeltas.reduce((a,b)=>a+b,0)/iterations,
      p95_delta: sorted[Math.floor(.95*(iterations-1))],
      max_delta: sorted.at(-1), exceed: exceedDelta,
      plus_one_p: (exceedDelta+1)/(iterations+1),
    },
    null: 'Independently permute valid word lengths among valid slots within each P0 line; retain each line’s exact token-length multiset, slot count, and invalid-slot mask. Recompute within-line and eligible between-line Pearson correlations.',
  };
}
const src = fs.readFileSync(process.argv[2] || 'data/transcriptions/eva_zl3b.txt', 'utf8');
console.log(JSON.stringify(analyze(src, Number(process.argv[3] || 1999)), null, 2));
