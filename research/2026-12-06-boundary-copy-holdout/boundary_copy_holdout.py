"""Exploratory loss on folios held out from fitting, not historically unseen."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import math
from pathlib import Path
import random
import re
import string

ALPHABET = string.ascii_lowercase

def rows(path):
    for line in path.read_text().splitlines():
        m = re.fullmatch(r'<(f(\d+)[rv]\d*)\.\d+,[^>]*P0>\s*(.*)', line)
        if not m:
            continue
        folio, number, s = m.groups()
        s = re.sub(r'<[%$]>', '', s)
        s = re.sub(r'<![^>]*>', '!', s).replace('<->', '.!.')
        tokens = [x if re.fullmatch('[a-z]+', x) else None for x in re.split(r'[.,]', s)]
        for i, (a, b) in enumerate(zip(tokens, tokens[1:]), 1):
            if a and b:
                pos = 'first' if i == 1 else 'last' if i == len(tokens)-1 else 'mid'
                yield int(number), (pos, min(len(a), 10), min(len(b), 10)), a[-1], b[0]

def held(folio):
    return int(sha256(f'boundary-copy-v1:{folio}'.encode()).hexdigest()[:8], 16) % 4 == 0

def run(path):
    data = list(rows(path))
    train = [r for r in data if not held(r[0])]
    test = [r for r in data if held(r[0])]
    assert train and test
    overall = Counter()
    reduced, baseline, conditional = (defaultdict(Counter) for _ in range(3))
    for _, key, a, b in train:
        overall[b] += 1
        reduced[key[0], key[2]][b] += 1
        baseline[key][b] += 1
        conditional[key, a][b] += 1
    def blend(c, b, parent, strength):
        return (c[b] + parent * strength) / (c.total() + strength)
    def p0(k, b):
        p = (overall[b] + 1) / (len(train) + len(ALPHABET))
        p = blend(reduced[k[0], k[2]], b, p, 20)
        return blend(baseline[k], b, p, 20)
    # Copy model P(b|a,k)=(1-q)*P0(b|k)+q*1[b=a]. Fit q on training only.
    inputs = [(p0(k, b), a == b) for _, k, a, b in train]
    def nll(q):
        return -sum(math.log((1-q)*p + q*same) for p, same in inputs)
    q = min((i/1000 for i in range(501)), key=nll)
    losses = defaultdict(lambda: [0., 0., 0., 0])
    actual, expected = 0, 0.
    for f, k, a, b in test:
        p = p0(k, b)
        actual += int(a == b)
        expected += p0(k, a)
        for j, prob in enumerate((p, (1-q)*p+q*(a == b), blend(conditional[k,a], b, p, 20))):
            losses[f][j] -= math.log2(prob)
        losses[f][3] += 1
    print(path.name, 'train', len(train), 'test', len(test), 'test folios',len(losses), 'q',q,
          'matching',actual, 'expected',round(expected, 2))
    print('loss baseline/copy/general', *(round(sum(x[j] for x in losses.values())/len(test),6) for j in range(3)))
    rng = random.Random(20261206)
    r = list(losses.values())
    sims = [[], []]
    for _ in range(4000):
        sample = rng.choices(r,k=len(r))
        n = sum(x[3] for x in sample)
        for j in (1,2):
            sims[j-1].append(sum(x[0]-x[j] for x in sample)/n)
    print('folio-bootstrap 95% loss gain copy/general', [tuple(round(x,6) for x in (sorted(s)[100],sorted(s)[3899])) for s in sims])

def synthetic(q):
    """Emit artificial P0 lines with no underlying message and known copy rate."""
    rng = random.Random(2706)
    for folio in range(1,151):
        for line in range(1,26):
            words = []
            for _ in range(8):
                size = rng.randint(3,8)
                word = ''.join(rng.choices('abcdefgh', k=size))
                if words and rng.random() < q:
                    word = words[-1][-1] + word[1:]
                words.append(word)
            yield f"<f{folio}r.{line},@P0> " + '.'.join(words)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*', type=Path)
    parser.add_argument('--controls', action='store_true')
    args = parser.parse_args()
    for path in args.paths:
        run(path)

    if args.controls:
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            for q in (0., .1):
                path = Path(tmp) / f'synthetic-q{q}.txt'
                path.write_text('\n'.join(synthetic(q)) + '\n')
                run(path)
