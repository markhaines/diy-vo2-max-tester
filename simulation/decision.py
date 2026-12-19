"""Weighted decision matrix. Scores are 1 (poor) to 5 (good) and are judgements: the reason for each is in docs/review/09-decision.md."""
import csv
import pathlib

import numpy as np

CRITERIA = ["absolute accuracy", "repeatability", "five-year cost", "can be verified", "safety", "frequent use", "low effort"]
OPTIONS = {
    "Zanppa as published":            [1, 1, 5, 1, 2, 4, 3],
    "Zanppa, maths and water fixed":  [2, 2, 5, 2, 2, 4, 2],
    "A: lowest-cost chamber":         [3, 4, 4, 3, 3, 4, 2],
    "B: inspired flow, chamber":      [4, 4, 3, 5, 3, 4, 1],
    "C: highest realistic DIY":       [4, 5, 2, 5, 3, 4, 1],
    "DIY breath-by-breath":           [2, 2, 2, 3, 3, 4, 1],
    "Calibre (new owner)":            [2, 2, 4, 1, 4, 5, 5],
    "VO2 Master":                     [3, 3, 1, 2, 4, 5, 5],
    "Used commercial cart":           [3, 3, 3, 3, 4, 4, 2],
    "Lab test twice a year":          [3, 3, 4, 4, 5, 1, 5],
    "Lab once a year plus power meter": [3, 4, 5, 4, 5, 3, 5],
}
WEIGHTS = {     # same order as CRITERIA
    "balanced":            [20, 20, 15, 15, 10, 10, 10],
    "cheapest":            [15, 15, 35, 10, 10, 5, 10],
    "best tracking":       [10, 35, 10, 15, 10, 15, 5],
    "best absolute value": [35, 15, 5, 25, 10, 5, 5],
    "least effort":        [15, 15, 10, 10, 10, 10, 30],
    "enjoys building":     [20, 25, 15, 20, 10, 10, 0],
}


def robustness(n=20000, seed=1):
    """Share of random cases in which each option ranks first: every score moved by -1, 0 or +1, weights drawn around balanced."""
    rng = np.random.default_rng(seed)
    s = np.array(list(OPTIONS.values()), float)
    s = np.clip(s + rng.integers(-1, 2, (n, *s.shape)), 1, 5)
    w = rng.dirichlet(np.array(WEIGHTS["balanced"]) / 10, n)
    best = np.einsum("nof,nf->no", s, w).argmax(1)
    return {o: float((best == i).mean()) for i, o in enumerate(OPTIONS)}


def total(scores, weights):
    return sum(s * w for s, w in zip(scores, weights)) / sum(weights)


if __name__ == "__main__":
    first = robustness()
    rows = [{"option": o, **{w: round(total(s, ws), 2) for w, ws in WEIGHTS.items()}, "ranked first": round(first[o], 3)} for o, s in OPTIONS.items()]
    with open(pathlib.Path(__file__).parent / "results" / "decision_matrix.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, rows[0].keys())
        wr.writeheader()
        wr.writerows(rows)
    for w in [*WEIGHTS, "ranked first"]:
        print(w, [(r["option"], r[w]) for r in sorted(rows, key=lambda r: -r[w])[:4]])
