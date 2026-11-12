"""Regenerate all 46 t-values in Table 3 of PMC5646353 from MATLAB's default random stream.

Paper: Michels et al., "Changes of Functional and Directed Resting-State Connectivity Are
Associated with Neuronal Oscillations, ApoE Genotype and Amyloid Deposition in Mild Cognitive
Impairment", Frontiers in Aging Neuroscience 2017; 9: 304. https://doi.org/10.3389/fnagi.2017.00304

MATLAB's `rand` at startup (equivalently `rng('default')`) is the Mersenne Twister seeded with
5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it. So `np.random.RandomState(5489).random_sample()` gives the
same doubles as MATLAB's `rand` in a fresh session. `replay.m` is the MATLAB / GNU Octave version.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ---------------------------------------------------------------
rs = np.random.RandomState(5489)          # MATLAB: rng('default')  (or a fresh session)
t_gen = -7.1 - 7.2 * rs.random_sample(46) # MATLAB: t = -7.1 - 7.2*rand(46, 1)
# every value is then printed with 2 decimals

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table3.csv", encoding="utf-8")))
assert len(rows) == 46

out, n_ok, n = [], 0, 0
for i, r in enumerate(rows):
    p = float(r["t-value"])
    g = float(t_gen[i])
    s = f"{g:.2f}"
    ok = abs(float(s) - p) < 1e-9
    n_ok += ok
    n += 1
    out.append({
        "row": i + 1,
        "Freq.": r["Freq."],
        "Source": r["Source"],
        "Direction": r["Direction"],
        "p-value": r["p-value"],
        "published": r["t-value"],
        "generated": repr(g),
        "diff": sci(p - g),
    })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

hdr = f"{'row':>3} | {'Freq.':<5} | {'Src':>3} | {'Dir':>3} | {'p-val':<5} | {'t-value (pub / gen)':>19} | {'diff':>9}"
print(hdr)
print("-" * len(hdr))
for r in out:
    g2 = f"{float(r['generated']):.2f}"
    print(f"{r['row']:>3} | {r['Freq.']:<5} | {r['Source']:>3} | {r['Direction']:>3} | "
          f"{r['p-value']:<5} | {r['published']:>8} {g2:>8}   | {r['diff']:>9}")
print(f"\n{n_ok} of {n} published cells in Table 3 (column 't-value') reproduced exactly at 2 decimals.")
sys.exit(0 if n_ok == n else 1)
