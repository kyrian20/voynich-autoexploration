"""Cross-check against the pinned third-party decoder, with no compound tokens."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import pandas as pd

decoder_path, script_path, tables_path, dante_path = sys.argv[1:]
spec = importlib.util.spec_from_file_location('reference_decoder', decoder_path)
decoder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(decoder)
tables = decoder.build_reverse_mappings(pd.read_csv(tables_path))
# Read the encoder functions only, then generate the same streams in memory.
code = Path(script_path).read_text().split("const fs = require('node:fs');")[0]
code += """
const fs = require('node:fs');
const [tablePath, plainPath] = process.argv.slice(1);
const csv = fs.readFileSync(tablePath,'utf8');
const lines = fs.readFileSync(plainPath,'utf8').split(/\\r?\\n/).slice(0,2000);
console.log(JSON.stringify([19,20261206,2706].map(q => [q,encoded(lines,csv,q)])));
"""
segments = [b for line in Path(dante_path).read_text().splitlines()[:2000] for b in line.split()]
streams = json.loads(subprocess.check_output(['node','-e',code,tables_path,dante_path],text=True))
results = []
for seed, words in streams:
    assert len(segments) == len(words)
    counts = dict(total=len(segments), uniqueCorrect=0, ambiguousIncludesCorrect=0, absentOrWrong=0)
    for word, plain in zip(words, segments):
        decoded = decoder.decrypt_naibbe_token(word,*tables,basic=True,compound=False)
        if plain == decoded:
            counts['uniqueCorrect'] += 1
        elif decoded.startswith('(') and decoded.endswith(')') and plain in decoded[1:-1].split('|'):
            counts['ambiguousIncludesCorrect'] += 1
        else:
            counts['absentOrWrong'] += 1
    results.append(dict(seed=seed, **counts))
print(json.dumps(results, indent=2))
