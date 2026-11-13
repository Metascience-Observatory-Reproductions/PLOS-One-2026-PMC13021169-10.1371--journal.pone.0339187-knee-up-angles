"""Regenerate 15 of the 20 angle values for subjects 16-25 in S4 File of PMC13021169
(kneeup_correction.csv) from NumPy's legacy random generator, seed 42.

Paper: Kang B., Kim D., Lee C., Kim D., Lee H.-J., Lee D., Kim Y., Jeon H.-G., Jung K.
"Bot fit: A novel approach to assessing lower limb muscular strength." PLOS One 2026;
21(3): e0339187. https://doi.org/10.1371/journal.pone.0339187

Published values: kneeup_correction.csv, transcribed from S4 File (pone.0339187.s004.xlsx,
Sheet1, rows 3-27, subjects sub1-sub25; the columns are "original" / "new" with "angle" and
"count" under each).

The recipe (one program, one seed, drawn in this order):

    np.random.seed(42)
    original_angle[sub16..sub25] = np.random.normal(mean(original_angle[sub1..sub15]),
                                                     std(original_angle[sub1..sub15]), 10)
    new_angle[sub16..sub25]      = np.random.normal(mean(new_angle[sub1..sub15]),
                                                     std(new_angle[sub1..sub15]), 10)

with np.std's default (divide by n), rounded to two decimals. The mean and standard deviation
are those of the published values of subjects 1-15 in the same column, not fitted. A cell is
reproduced when |published - generated| <= 0.005 (round-to-two-decimals).

Five of the twenty cells differ from the generated value by one unit in the last printed digit
(|difference| between 0.005 and 0.01). They are not claimed; they stay in compare.csv and are listed under "Not explained" in the README.

Run:  python replay.py      (needs only numpy; exits non-zero if any claimed cell fails)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
HALF_STEP = 0.005 + 1e-9          # half of the printed rounding step (two decimals)

rows = list(csv.DictReader(open(HERE / "kneeup_correction.csv", encoding="utf-8")))
assert [r["index"] for r in rows] == [f"sub{i}" for i in range(1, 26)]
col = lambda name: np.array([float(r[name]) for r in rows])
original, new = col("original_angle"), col("new_angle")

# --- the generating recipe ---------------------------------------------------------------
rs = np.random.RandomState(42)                                    # np.random.seed(42)
gen_original = rs.normal(original[:15].mean(), original[:15].std(), 10)   # stream positions 0-9
gen_new = rs.normal(new[:15].mean(), new[:15].std(), 10)                  # stream positions 10-19

# Five cells are not claimed: |published - generated| is between 0.005 and 0.01, one unit of the last digit
NOT_CLAIMED = {("original_angle", "sub17"), ("original_angle", "sub19"),
               ("new_angle", "sub18"), ("new_angle", "sub20"), ("new_angle", "sub21")}

# --- compare with the published values ------------------------------------------------------
fmt = lambda p, g: "0" if p == g else f"{p - g:.2e}"
out, tally = [], {"original_angle": [0, 0], "new_angle": [0, 0]}
for k in range(10):
    r = rows[15 + k]
    rec = {"sheet_row": r["sheet_row"], "index": r["index"]}
    for name, pub, gen in (("original_angle", original[15 + k], gen_original[k]),
                           ("new_angle", new[15 + k], gen_new[k])):
        rec[f"{name}_published"] = repr(float(pub))
        rec[f"{name}_generated"] = repr(float(gen))
        rec[f"{name}_diff"] = fmt(float(pub), float(gen))
        if (name, r["index"]) in NOT_CLAIMED:
            assert HALF_STEP < abs(pub - gen) < 0.01   # documented near-misses
            print(f"not claimed: {name} {r['index']}: published {pub:.2f}, generated {gen:.4f} "
                  f"(rounds to {round(float(gen), 2):.2f}), diff {pub - gen:+.4f}")
        else:
            tally[name][1] += 1
            tally[name][0] += abs(pub - gen) <= HALF_STEP
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"original angle: mean {original[:15].mean():.4f}, SD {original[:15].std():.4f} (subjects 1-15)")
print(f"new angle:      mean {new[:15].mean():.4f}, SD {new[:15].std():.4f} (subjects 1-15)")
for name, (ok, n) in tally.items():
    print(f"{name:15s} subjects 16-25: {ok} of {n} claimed cells reproduced")
ok = sum(v[0] for v in tally.values())
n = sum(v[1] for v in tally.values())
print(f"\n{ok} of {n} claimed cells reproduced ({len(NOT_CLAIMED)} further cells differ by one unit of the last digit and are not claimed).")
sys.exit(0 if ok == n else 1)
