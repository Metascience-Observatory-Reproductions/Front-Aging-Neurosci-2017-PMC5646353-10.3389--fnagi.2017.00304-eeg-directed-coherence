"""Internal-consistency checks on Table 3, Table 2 and Table 1 of PMC5646353 (no generator needed).

1. Table 3's 'p-value' column (*p < 0.001 vs **p < 0.0001) does not follow 't-value': both star
   categories have identical mean |t| (11.13) and overlapping ranges, and the stars occur in 6
   contiguous runs down the table.
2. Table 3 vs Table 2C and the text: Table 2C and the text report no significant global RPDC
   differences in delta, theta or gamma (with equal group means 0.13 vs 0.13 in gamma and MCI > HC
   0.17 vs 0.16 in theta), whereas Table 3 reports large negative t-values (-14.09 to -7.33,
   HC > MCI, p < 0.001 or p < 0.0001) for every source and direction across all five bands.
3. Main-text citations of Table 3: the two t-values quoted in the text (12.97 and -13.68) match
   rows 1 and 4 of Table 3.
4. Table 1 and Table 2 summary checks: sex counts (13 M / 5 F = 18 vs group size 17), MMSE SD
   in Table 1 (0.5) vs text (1.4), and two-sample t-statistics from the printed mean ± SD.

Run:  python checks.py
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table3.csv", encoding="utf-8")))
t_vals = np.array([float(r["t-value"]) for r in rows])
stars = np.array([r["p-value"] for r in rows])
bands = ["delta", "theta", "alpha", "beta", "gamma"]

print("1. Table 3 'p-value' stars (*p < 0.001, **p < 0.0001) vs 't-value'")
for s, label in (("*", "p < 0.001"), ("**", "p < 0.0001")):
    ab = np.abs(t_vals[stars == s])
    print(f"   {s:2s} ({label:10s}): n = {len(ab):2d}, |t| range {ab.min():5.2f} to {ab.max():5.2f}, "
          f"mean {ab.mean():.2f} ± {ab.std(ddof=1):.2f}")
p_32 = 2 * stats.t.sf(np.abs(t_vals).min(), df=32)
print(f"   Smallest |t| in Table 3 is |t| = {np.abs(t_vals).min():.2f} (row 32, marked '**'): "
      f"two-tailed p(df=32) = {p_32:.2e} (Bonferroni x46: {46 * p_32:.2e}).")
print("   Within-band inversions where a smaller |t| has more stars than a larger |t|:")
print(f"     delta, Direction  1: Source 1 has t = {t_vals[0]:6.2f} ({stars[0]}), "
      f"Source 3 has t = {t_vals[2]:6.2f} ({stars[2]})")
print(f"     gamma, Direction  1: Source 2 has t = {t_vals[37]:6.2f} ({stars[37]}), "
      f"Source 3 has t = {t_vals[38]:6.2f} ({stars[38]})")

runs = []
for i, s in enumerate(stars, 1):
    if not runs or runs[-1][0] != s:
        runs.append([s, i, i])
    else:
        runs[-1][2] = i
run_str = ", ".join(f"rows {a}-{b}: {s} ({b - a + 1})" if a != b else f"row {a}: {s} (1)"
                    for s, a, b in runs)
print(f"   Contiguous runs of stars ({len(runs)} runs in 46 rows): {run_str}")

print("\n2. Table 3 (per-source RPDC t-values) vs Table 2C (global RPDC mean ± std)")
TABLE2C = {
    "delta": ((0.17, 0.03), (0.18, 0.03), "n.s."),
    "theta": ((0.17, 0.04), (0.16, 0.03), "n.s."),
    "alpha": ((0.15, 0.02), (0.21, 0.03), "p = 0.002, t = 4.5"),
    "beta":  ((0.19, 0.03), (0.25, 0.02), "p = 0.002, t = 4.4"),
    "gamma": ((0.13, 0.03), (0.13, 0.02), "n.s."),
}
for b in bands:
    (m_mci, s_mci), (m_hc, s_hc), txt_rep = TABLE2C[b]
    tb = t_vals[[r["Freq."] == b for r in rows]]
    print(f"   {b:5s}  Table 2C: MCI {m_mci:.2f} ± {s_mci:.2f}, HC {m_hc:.2f} ± {s_hc:.2f} ({txt_rep:<18s}) | "
          f"Table 3 ({len(tb):2d} rows): t in [{tb.min():6.2f}, {tb.max():6.2f}], mean {tb.mean():6.2f}")

print("\n3. Main-text citations of Table 3 (Results -> 'EEG: Directed Source Coherence (RPDC)')")
print(f"   Row 1 (delta, Source 1, Direction  1): Table 3 has t = {t_vals[0]:.2f} ({stars[0]}); "
      "text reports '(p < 0.001, t = 12.97)'")
print(f"   Row 4 (delta, Source 1, Direction -1): Table 3 has t = {t_vals[3]:.2f} ({stars[3]}); "
      "text reports '(p < 0.00, t = -13.68)'")

print("\n4. Table 1 (Demographics) checks (n = 17 HC, n = 17 MCI)")
print("   Sex counts in Table 1: HC '13 M/5 F' (sum = 18 != 17), MCI '13 M/5 F' (sum = 18 != 17)")
se_tab1 = np.sqrt((0.6**2 + 0.5**2) / 17)
se_text = np.sqrt((0.6**2 + 1.4**2) / 17)
t_tab1 = (29.65 - 28.41) / se_tab1
t_text = (29.65 - 28.41) / se_text
print(f"   MMSE: Table 1 prints HC 29.65 (0.6) vs MCI 28.41 (0.5), p = 0.002 "
      f"(two-sample t = {t_tab1:.2f}, p = {2 * stats.t.sf(t_tab1, 32):.2e})")
print(f"         Text prints    HC 29.6 (SD: 0.6) vs MCI 28.4 (SD: 1.4), t = 3.4, p = 0.0012 "
      f"(with SD 1.4: t = {t_text:.2f}, p = {2 * stats.t.sf(t_text, 32):.4f})")
