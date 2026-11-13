"""Consistency checks for PMC13021169 (S4 File, kneeup_correction.csv). They need no detector.

1. How the recipe in replay.py does against the printed digits, and what the five near-misses look like.
2. What other choices of the recipe's mean and SD would do (sample SD; a free fit).
3. Fig 6A's printed mean +- SD against the sheet.
4. The counts columns.
5. Repeated values.
6. What the saved `rngdetect screen` output found in the sheet (screen/out/*.json).

Run:  python checks.py      (numpy and scipy)
"""

import csv
import itertools
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "kneeup_correction.csv", encoding="utf-8")))
col = lambda name: np.array([float(r[name]) for r in rows])
O, OC, N, NC = col("original_angle"), col("original_count"), col("new_angle"), col("new_count")
z = np.random.RandomState(42).standard_normal(20)          # numpy legacy, seed 42, normal draws
Z = {"original angle": z[:10], "new angle": z[10:]}
PUB = {"original angle": O[15:], "new angle": N[15:]}
FULL = {"original angle": O, "new angle": N}


def minimax(y, zz):
    """smallest t such that some a, b give |a + b*zz - y| <= t for every value."""
    A, b = [], []
    for zi, yi in zip(zz, y):
        A += [[1, zi, -1], [-1, -zi, -1]]
        b += [yi, -yi]
    r = linprog([0, 0, 1], A_ub=A, b_ub=b, bounds=[(None, None)] * 3)
    return r.x


print("1. Recipe: mean and np.std of subjects 1-15, applied to the seed-42 normal draws")
alld = []
for name in Z:
    m, s = FULL[name][:15].mean(), FULL[name][:15].std()
    g = m + s * Z[name]
    d = PUB[name] - g
    alld += list(d)
    exact = int((np.round(g, 2) == PUB[name]).sum())
    print(f"   {name}: mean {m:.4f}, SD {s:.4f}; {exact} of 10 equal the generated value rounded to two decimals")
    for k in np.nonzero(np.abs(d) > 0.005)[0]:
        print(f"      sub{16 + k}: published {PUB[name][k]:.2f}, generated {g[k]:.4f}, difference {d[k]:+.4f}")
print(f"   largest |difference| over all 20 cells: {np.abs(alld).max():.4f} (a pure rounding to two decimals gives at most 0.005)")

print("\n2. Other choices")
for name in Z:
    y = PUB[name]
    m, s1 = FULL[name][:15].mean(), FULL[name][:15].std(ddof=1)
    n1 = int((np.round(m + s1 * Z[name], 2) == y).sum())
    a, b, t = minimax(y, Z[name])
    best = 0
    for drop in range(0, 4):
        if any(minimax(y[[i for i in range(10) if i not in dr]], Z[name][[i for i in range(10) if i not in dr]])[2] <= 0.005 + 1e-9
               for dr in itertools.combinations(range(10), drop)):
            best = 10 - drop
            break
    print(f"   {name}: sample SD (n-1) instead: {n1} of 10 equal; free fit a + b*draw: no map reproduces all 10 "
          f"(smallest possible maximum miss {t:.4f} vs 0.005); at most {best} of 10 can be reproduced by one map "
          f"(a = {a:.4f}, b = {b:.4f} for the all-cell minimax)")

print("\n3. Fig 6A (page 12) prints mean +- SD above each bar; recomputed from the sheet")
LABEL = {"original count": (OC, "100.5 +- 9.5 [reps]"), "original angle": (O, "70.5 +- 18.4 [deg]"),
         "new count": (NC, "95.5 +- 7.2 [reps]"), "new angle": (N, "85.1 +- 7.0 [deg]")}
for name, (x, lab) in LABEL.items():
    print(f"   {name:15s} label {lab:20s} all 25 rows: mean {x.mean():8.4f}, SD (n) {x.std():.4f}, SD (n-1) {x.std(ddof=1):.4f}"
          f" | subjects 1-15 only: mean {x[:15].mean():8.4f}, SD (n) {x[:15].std():.4f}")
print("   The angle labels equal the 25-row values (SD with divisor n; the sheet's own `std` row, STDEV.S, uses n-1);")
print("   the count labels are 0.06-0.07 below the 25-row values (truncated rather than rounded?). Over subjects 1-15 only,")
print("   the angle bars would read 66.9 +- 20.1 and 87.4 +- 7.2. Subjects 16-25 supply 10 of the 25 values in each angle bar.")

print("\n4. Counts columns (not found in any generator by the screen, see 6)")
C, E = OC[15:], NC[15:]
d = [int(v) for v in C - E]
print(f"   subjects 16-25: original count and new count correlate at r = {np.corrcoef(C, E)[0, 1]:.4f}; original - new = {d}")
a, b, t = minimax(E, C)
print(f"   new = {b:.2f} * original + {a:.2f} within +-{t:.2f} for all ten (a rounding band is +-0.5)")
inside = int((np.abs(NC[:15] - (a + b * OC[:15])) <= 0.5 + 1e-9).sum())
print(f"   the same line puts {inside} of the 15 counts of subjects 1-15 within +-0.5; original - new there = {[int(v) for v in OC[:15] - NC[:15]]}")

print("\n5. Repeated values")
pairs = [(i + 1, j + 1) for i, j in itertools.combinations(range(25), 2) if O[i] == O[j] and N[i] == N[j]]
print(f"   subjects with identical original AND new angle: {pairs} (counts: "
      + ", ".join(f"sub{i} {int(OC[i - 1])}/{int(NC[i - 1])}, sub{j} {int(OC[j - 1])}/{int(NC[j - 1])}" for i, j in pairs) + ")")
print(f"   original angle 62.18 for sub20 and sub21: the two draws differ by {abs(z[4] - z[5]):.2e} of an SD "
      f"({abs(z[4] - z[5]) * O[:15].std():.2e} deg), so they print identically")

print("\n6. The saved `rngdetect screen` of the sheet (screen/screen_input.csv; deep, GPU, all indexed generators)")
for p in sorted((HERE / "screen" / "out").glob("*.json")):
    d = json.load(open(p))
    print(f"   {d['n_sequences']} sequences tested (columns: original/new angle over subjects 1-15 and over all 25; counts over all 25 and over 16-25)")
    for h in d["hits"]:
        print(f"   hit: {h['family']}, {h['generator']} seed {h['seed']}, stream position {h['offset']}, {h['n']} values at rows {h['obs_start'] + 1}-{h['obs_end']}")
    fam = {h["family"] for h in d["hits"]}
    print("   no hit for: " + ", ".join(f for f in ("original_angle_sub1_15", "new_angle_sub1_15", "original_count_all25", "new_count_all25",
                                                    "original_count_sub16_25", "new_count_sub16_25") if f not in fam))
