#!/usr/bin/env node
// Blind two-token boundary recovery controls; protocol frozen 2026-12-07.
const fs = require("node:fs");

const specs = [
  {
    name: "Latin",
    path: "data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt",
    anchor: "GALLIA est omnis",
    encoding: "latin1",
    blob: "5c97ce10bcc81960dccd440b7a6fefd97b3d4626",
  },
  {
    name: "Italian",
    path: "data/reference_corpora/italian/dante_divina_commedia.txt",
    anchor: "Nel mezzo del cammin",
    encoding: "utf8",
    blob: "97bcdbe34b864bbb2ef4dc31abc39a6005a162c9",
  },
];

function tokens(line) {
  return line.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().match(/[a-z]+/g) || [];
}
function shift(text, amount) {
  return text.replace(/[a-z]/g, c =>
    String.fromCharCode(97 + (c.charCodeAt(0) - 97 + amount + 26) % 26)
  );
}
function counts() {
  return { n: 0, unique: 0, ambiguous: 0, wrongUnique: 0, wrongAmbiguous: 0, zero: 0 };
}
function splitCandidates(text, dictionary) {
  const splits = [];
  for (let i = 1; i < text.length; i++) {
    if (dictionary.has(text.slice(0, i)) && dictionary.has(text.slice(i))) splits.push(i);
  }
  return splits;
}
function classify(out, expectedText, expectedCut, decoded, candidates) {
  out.n++;
  if (decoded === expectedText && candidates.includes(expectedCut)) {
    out[candidates.length === 1 ? "unique" : "ambiguous"]++;
  } else {
    out[candidates.length === 0 ? "zero" : candidates.length === 1 ? "wrongUnique" : "wrongAmbiguous"]++;
  }
}
function analyze(spec) {
  const source = fs.readFileSync(spec.path, spec.encoding);
  const at = source.indexOf(spec.anchor);
  if (at < 0) throw new Error(`anchor missing: ${spec.path}`);
  const lines = source.slice(at).split(/\r?\n/).slice(0, 1000);
  if (lines.length !== 1000) throw new Error(`expected 1000 physical lines: ${spec.path}`);
  const dictionary = new Set(lines.slice(0, 500).flatMap(tokens));
  const result = { name: spec.name, source_blob: spec.blob, lines: lines.length, dictionary: dictionary.size,
    direct: counts(), known_key_caesar: counts() };
  for (const line of lines.slice(500)) {
    const words = tokens(line);
    for (let i = 1; i < words.length; i++) {
      const first = words[i - 1], second = words[i];
      const original = first + second;
      const directCandidates = splitCandidates(original, dictionary);
      classify(result.direct, original, first.length, original, directCandidates);
      const encrypted = shift(original, 7);
      const decoded = shift(encrypted, -7);
      const cipherCandidates = splitCandidates(decoded, dictionary);
      classify(result.known_key_caesar, original, first.length, decoded, cipherCandidates);
    }
  }
  result.direct.unique_rate = result.direct.unique / result.direct.n;
  result.direct.unique_given_original_cut =
    result.direct.unique / (result.direct.unique + result.direct.ambiguous);
  return result;
}
console.log(JSON.stringify(specs.map(analyze), null, 2));
