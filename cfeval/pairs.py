import random
from cfeval.model import p_win

def make_pairs(changes, n, seed=0, scale=400):
    rng = random.Random(seed)
    out = []
    while len(out) < n:
        a, b = rng.sample(changes, 2)
        if a["rank"] == b["rank"]:
            continue
        p = p_win(a["oldRating"], b["oldRating"], scale)
        y = 1 if a["rank"] < b["rank"] else 0
        out.append((p, y))
    return out

def make_pairs_gap(changes, n, seed=0, scale=400):
    rng = random.Random(seed)
    out = []
    while len(out) < n:
        a, b = rng.sample(changes, 2)
        if a["rank"] == b["rank"]:
            continue
        hi, lo = (a, b) if a["oldRating"] >= b["oldRating"] else (b, a)
        p = p_win(hi["oldRating"], lo["oldRating"], scale)
        y = 1 if hi["rank"] < lo["rank"] else 0
        out.append((p, y, hi["oldRating"] - lo["oldRating"]))
    return out