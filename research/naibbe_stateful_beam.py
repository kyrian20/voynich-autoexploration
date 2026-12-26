"""Beam inference over Naibbe finite-deck states; candidates are supplied by a glyph inverse."""
from __future__ import annotations
from dataclasses import dataclass

from naibbe_stateful_deck import INITIAL, draw

@dataclass(frozen=True)
class Path:
    score: float
    state: tuple[int, ...]
    text: str
    last: str

def infer(candidate_rows, language_logprob, beam_width=256):
    """Infer a class/plaintext path jointly with deck depletion.

    Candidate classes unavailable in a particular beam state are impossible
    transitions and are discarded. If every transition is impossible, return
    None. This is a bounded beam approximation, not exact posterior inference.
    """
    if beam_width < 1:
        raise ValueError("beam_width must be positive")
    keys=tuple(INITIAL)
    start=tuple(INITIAL[k] for k in keys)
    beam=[Path(0.0,start,"","")]
    for row in candidate_rows:
        expanded={}
        for path in beam:
            state=dict(zip(keys,path.state))
            for cand in row:
                cls=cand["deck_class"]
                try:
                    post, deck_lp=draw(state,cls)
                except ValueError as exc:
                    # An exhausted class is an impossible candidate, not a
                    # fatal error for other paths in the beam.
                    if str(exc).startswith("deck class unavailable: "):
                        continue
                    raise
                plain=cand["plaintext"]
                if not plain:
                    continue
                lp=path.score+deck_lp+float(cand.get("log_emission",0.0))
                prev=path.last
                for ch in plain:
                    lp+=language_logprob(prev,ch)
                    prev=ch
                candidate=Path(lp,tuple(post[k] for k in keys),path.text+plain,prev)
                identity=(candidate.state,candidate.last)
                old=expanded.get(identity)
                if old is None or candidate.score>old.score:
                    expanded[identity]=candidate
        if not expanded:
            return None
        beam=sorted(expanded.values(),key=lambda p:p.score,reverse=True)[:beam_width]
    return max(beam,key=lambda p:p.score)
