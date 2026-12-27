#!/usr/bin/env python3
"""Exploratory F04 replication with hard barriers and physical line continuity.
No EXP ID: exploratory audit only. Requires data/transcriptions/eva_zl3b.txt.
"""
import json, math, random, re
from collections import defaultdict

SRC = "data/transcriptions/eva_zl3b.txt"
SEED = 20261227
N_PERM = 5000
LOCUS = re.compile(r"^<(f\d+[rv]\d*)\.(\d+),[^>]*P0>\s*(.*)$")

def pearson(pairs):
    n=len(pairs)
    if n < 3: return None
    xs=[x for x,y in pairs]; ys=[y for x,y in pairs]
    mx=sum(xs)/n; my=sum(ys)/n
    vx=sum((x-mx)**2 for x in xs); vy=sum((y-my)**2 for y in ys)
    if vx==0 or vy==0: return None
    return sum((x-mx)*(y-my) for x,y in pairs)/math.sqrt(vx*vy)

def tokenize_segments(body):
    # Every explicit EVA punctuation/illustration marker is a hard barrier.
    body=re.sub(r"<[^>]*>", " | ", body)
    body=re.sub(r"\{[^}]*\}|\[[^]]*\]", " | ", body)
    out=[]
    for seg in re.split(r"[.|,;:!?]|<->|\|", body):
        toks=re.findall(r"[a-z]+", seg.lower())
        if toks: out.append([len(t) for t in toks])
    return out

def main():
    pages=defaultdict(list)
    with open(SRC,encoding="utf-8") as f:
        for raw in f:
            m=LOCUS.match(raw.strip())
            if not m: continue
            page,line,body=m.group(1),int(m.group(2)),m.group(3)
            segs=tokenize_segments(body)
            flat=[x for seg in segs for x in seg]
            if flat: pages[page].append({"line":line,"segments":segs,"flat":flat})
    within=[]
    vertical=[]
    for page, rows in pages.items():
        rows.sort(key=lambda r:r["line"])
        for r in rows:
            for seg in r["segments"]:
                within.extend(zip(seg[:-1],seg[1:]))
        for a,b in zip(rows[:-1],rows[1:]):
            if b["line"] == a["line"]+1:
                # only connect true end/start; never bridge missing loci or folios
                vertical.append((a["segments"][-1][-1],b["segments"][0][0]))
    observed={"within_line":pearson(within),"vertical_consecutive_loci":pearson(vertical)}
    rng=random.Random(SEED)
    null_within=[]; null_vertical=[]
    # Within-line null: independently permute each line's observed token lengths.
    source_segments=[seg for rows in pages.values() for r in rows for seg in r["segments"] if len(seg)>=2]
    source_lines = source_segments  # Preserve hard barriers in the within-line null.
    for _ in range(N_PERM):
        wp=[]
        for seq in source_lines:
            q=seq[:]; rng.shuffle(q); wp.extend(zip(q[:-1],q[1:]))
        null_within.append(pearson(wp))
        # Vertical null: shuffle receiver starts within each folio, keeping senders fixed.
        vp=[]
        for rows in pages.values():
            rows=sorted(rows,key=lambda r:r["line"])
            pairs=[(a,b) for a,b in zip(rows[:-1],rows[1:]) if b["line"]==a["line"]+1]
            starts=[b["segments"][0][0] for a,b in pairs]
            rng.shuffle(starts)
            vp.extend((a["segments"][-1][-1],s) for (a,b),s in zip(pairs,starts))
        null_vertical.append(pearson(vp))
    def summarize(obs, vals):
        vals=[x for x in vals if x is not None]
        if obs is None or not vals: return {"observed":obs,"null_n":len(vals)}
        return {"observed":obs,"null_n":len(vals),
                "null_mean":sum(vals)/len(vals),
                "empirical_two_sided_p":(1+sum(abs(x)>=abs(obs) for x in vals))/(1+len(vals))}
    result={"source":SRC,"seed":SEED,"permutations":N_PERM,
            "folios":len(pages),"within_pairs":len(within),"vertical_pairs":len(vertical),
            "within_line":summarize(observed["within_line"],null_within),
            "vertical_consecutive_loci":summarize(observed["vertical_consecutive_loci"],null_vertical),
            "limitations":["exploratory, not a registered EXP","simple Pearson length covariance only",
              "permutations are line/folio constrained but not a full matched positional null",
              "P0 loci only; transcript annotations and tokenization remain consequential",
              "no inference about language, meaning, or decipherment"]}
    print(json.dumps(result,indent=2,sort_keys=True))
    with open("research/experiments/f04_barrier_continuity_audit.json","w") as f: json.dump(result,f,indent=2,sort_keys=True)
    with open("research/experiments/f04_barrier_continuity_audit.md","w") as f:
        f.write("# F04 barrier and continuity audit\n\n")
        f.write("Exploratory audit only; no EXP ID and no decipherment claim.\n\n")
        f.write("```json\n"+json.dumps(result,indent=2,sort_keys=True)+"\n```\n")
if __name__=="__main__": main()
