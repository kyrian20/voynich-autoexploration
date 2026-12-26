"""Exact finite-deck transition primitives for the pinned Naibbe 78-card deck."""
import math
INITIAL={"alpha":28,"beta1":14,"beta2":11,"beta3":11,"gamma1":7,"gamma2":7}
TOTAL=sum(INITIAL.values())

def normalize_state(state):
    if set(state)!=set(INITIAL) or any(type(v) is not int or v<0 for v in state.values()) or sum(state.values())>TOTAL:
        raise ValueError("invalid remaining-deck state")
    return dict(state)

def ready_state(state):
    state=normalize_state(state)
    return dict(INITIAL) if sum(state.values())==0 else state

def probabilities(state):
    state=ready_state(state); n=sum(state.values())
    return {k:v/n for k,v in state.items() if v}

def draw(state,deck_class):
    state=ready_state(state); n=sum(state.values()); count=state.get(deck_class,0)
    if count<=0: raise ValueError("deck class unavailable: "+str(deck_class))
    post=dict(state); post[deck_class]-=1
    return post,math.log(count/n)

def draw_pair(state,first,second):
    state,lp1=draw(state,first)
    state,lp2=draw(state,second)
    return state,lp1+lp2

def sequence_logprob(deck_classes):
    state=dict(INITIAL); score=0.0
    for deck_class in deck_classes:
        state,lp=draw(state,deck_class); score+=lp
    return score
