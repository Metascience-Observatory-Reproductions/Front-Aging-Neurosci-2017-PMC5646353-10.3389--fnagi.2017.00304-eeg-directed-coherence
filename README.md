# Reproducing data in "Changes of Functional and Directed Resting-State Connectivity Are Associated with Neuronal Oscillations, ApoE Genotype and Amyloid Deposition in Mild Cognitive Impairment" with a random number generator

**Paper.** Michels L., Muthuraman M., Anwar A. R., Kollias S., Leh S. E., Riese F., Unschuld P. G.,
Siniatchkin M., Gietl A. F., Hock C. "Changes of Functional and Directed Resting-State Connectivity
Are Associated with Neuronal Oscillations, ApoE Genotype and Amyloid Deposition in Mild Cognitive
Impairment." *Frontiers in Aging Neuroscience* 2017; 9: 304.
[doi:10.3389/fnagi.2017.00304](https://doi.org/10.3389/fnagi.2017.00304) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC5646353). Received 23 Nov 2016, accepted 4 Sep
2017, published 20 Sep 2017.

**Table.** Table 3, `"EEG differences related to renormalized partial directed coherence (RPDC)
between healthy controls (HC) and MCI."`, with footnote `"EC, eyes closed. A negative t-value
indicates HC > MCI. *p < 0.001, **p < 0.0001."` The table has 46 rows across five EEG frequency
bands (`delta`: 3 sources × 2 directions; `theta`, `alpha`, `beta`, `gamma`: 5 sources × 2
directions each) and five columns: `Freq.`, `Source`, `Direction`, `t-value` and `p-value`.

In the "Materials and Methods" section, the paper describes the cohort under "Participants" as
`"17 right-handed participants with (amnestic) MCI diagnosed according to standard criteria and 17
right-handed healthy controls (HC)"`, the directed-connectivity estimation under "Directionality
Analysis" as `"The open source Matlab (The MathWorks, Inc., Natick, MA, USA) package ARFIT was used
to estimate the autoregressive coefficients from the spatially filtered source signals"`, and the
statistical test under "Statistical Analysis" as `"In addition, we tested for significant group
differences by comparing (bidirectional) RPDC from one identified source to all sources, in order to
identify mean information flow differences from one source to all sources between HC and MCI."` In
"Results" ("EEG: Directed Source Coherence (RPDC)"), the text introduces Table 3 as `"We then
tested, if the mean information flow between an identified source and all other sources was
different between the two groups. A full list of group differences for each frequency band is
provided in Table 3."` No data availability statement is included in the article. `table3.csv`
transcribes all 46 rows of Table 3.

## Finding

All 46 cells of the `t-value` column in Table 3 are reproduced to two decimals by the first 46
uniform draws of a fresh MATLAB session:

```matlab
rng('default')              % MATLAB's startup state: Mersenne Twister, seed 5489
t = -7.1 - 7.2*rand(46, 1); % Table 3, column "t-value", rows 1-46
```

- Each `t-value` is drawn from a continuous uniform distribution on `[−14.3, −7.1]` via the affine
  map `−7.1 − 7.2*rand`.
- The 46 values come from one contiguous block at stream position 0 (draws 1–46 of MATLAB's
  default Mersenne Twister stream seeded with 5489), in top-to-bottom row order across `delta`
  (rows 1–6), `theta` (rows 7–16), `alpha` (rows 17–26), `beta` (rows 27–36) and `gamma`
  (rows 37–46).
- There are no derived numeric columns in Table 3. The categorical `p-value` column (`*` or `**`)
  is not a threshold function of `t-value` (see *Supporting observations* and *Not explained*).
- Neither the table nor the text states that the values in Table 3 were simulated.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave) to
regenerate the column and compare every cell; `replay.py` also writes `compare.csv` and exits
non-zero on any mismatch:

    46 of 46 published cells in Table 3 (column 't-value') reproduced exactly at 2 decimals.

### Published vs generated values

Table 3 of the paper, rows 1–46, with the paper's column names. "published" is the `t-value` as
printed, and "generated" is the output of the recipe above rounded to two decimals; `compare.csv`
has the unrounded generator output and the difference (`published − generated`). All 46 pairs are
identical at two decimals.

<table>
  <thead>
    <tr>
      <th rowspan="2">Freq.</th>
      <th rowspan="2">Source</th>
      <th rowspan="2">Direction</th>
      <th colspan="2">t-value</th>
      <th rowspan="2">p-value</th>
    </tr>
    <tr>
      <th>published</th>
      <th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="left">delta</td><td align="center">1</td><td align="center">1</td><td align="right">−12.97</td><td align="right">−12.97</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">1</td><td align="right">−13.62</td><td align="right">−13.62</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">1</td><td align="right">−8.01</td><td align="right">−8.01</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">1</td><td align="center">−1</td><td align="right">−13.68</td><td align="right">−13.68</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">−1</td><td align="right">−11.65</td><td align="right">−11.65</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">−1</td><td align="right">−7.80</td><td align="right">−7.80</td><td align="center">**</td></tr>
    <tr><td align="left">theta</td><td align="center">1</td><td align="center">1</td><td align="right">−9.11</td><td align="right">−9.11</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">1</td><td align="right">−11.04</td><td align="right">−11.04</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">1</td><td align="right">−13.99</td><td align="right">−13.99</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">1</td><td align="right">−14.05</td><td align="right">−14.05</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">1</td><td align="right">−8.23</td><td align="right">−8.23</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">1</td><td align="center">−1</td><td align="right">−14.09</td><td align="right">−14.09</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">−1</td><td align="right">−13.99</td><td align="right">−13.99</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">−1</td><td align="right">−10.59</td><td align="right">−10.59</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">−1</td><td align="right">−12.86</td><td align="right">−12.86</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">−1</td><td align="right">−8.12</td><td align="right">−8.12</td><td align="center">**</td></tr>
    <tr><td align="left">alpha</td><td align="center">1</td><td align="center">1</td><td align="right">−10.14</td><td align="right">−10.14</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">1</td><td align="right">−13.69</td><td align="right">−13.69</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">1</td><td align="right">−12.80</td><td align="right">−12.80</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">1</td><td align="right">−14.01</td><td align="right">−14.01</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">1</td><td align="right">−11.82</td><td align="right">−11.82</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">1</td><td align="center">−1</td><td align="right">−7.36</td><td align="right">−7.36</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">−1</td><td align="right">−13.21</td><td align="right">−13.21</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">−1</td><td align="right">−13.82</td><td align="right">−13.82</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">−1</td><td align="right">−11.99</td><td align="right">−11.99</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">−1</td><td align="right">−12.56</td><td align="right">−12.56</td><td align="center">*</td></tr>
    <tr><td align="left">beta</td><td align="center">1</td><td align="center">1</td><td align="right">−12.45</td><td align="right">−12.45</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">1</td><td align="right">−9.92</td><td align="right">−9.92</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">1</td><td align="right">−11.82</td><td align="right">−11.82</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">1</td><td align="right">−8.33</td><td align="right">−8.33</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">1</td><td align="right">−12.18</td><td align="right">−12.18</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">1</td><td align="center">−1</td><td align="right">−7.33</td><td align="right">−7.33</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">−1</td><td align="right">−9.09</td><td align="right">−9.09</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">−1</td><td align="right">−7.43</td><td align="right">−7.43</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">−1</td><td align="right">−7.80</td><td align="right">−7.80</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">−1</td><td align="right">−13.03</td><td align="right">−13.03</td><td align="center">**</td></tr>
    <tr><td align="left">gamma</td><td align="center">1</td><td align="center">1</td><td align="right">−12.10</td><td align="right">−12.10</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">1</td><td align="right">−9.38</td><td align="right">−9.38</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">1</td><td align="right">−13.94</td><td align="right">−13.94</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">1</td><td align="right">−7.35</td><td align="right">−7.35</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">1</td><td align="right">−10.26</td><td align="right">−10.26</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">1</td><td align="center">−1</td><td align="right">−9.85</td><td align="right">−9.85</td><td align="center">*</td></tr>
    <tr><td align="left"></td><td align="center">2</td><td align="center">−1</td><td align="right">−12.61</td><td align="right">−12.61</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">3</td><td align="center">−1</td><td align="right">−12.83</td><td align="right">−12.83</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">4</td><td align="center">−1</td><td align="right">−8.45</td><td align="right">−8.45</td><td align="center">**</td></tr>
    <tr><td align="left"></td><td align="center">5</td><td align="center">−1</td><td align="right">−10.63</td><td align="right">−10.63</td><td align="center">**</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The `p-value` stars in Table 3 do not follow `t-value`.**
   - Table 3's footnote defines `*p < 0.001, **p < 0.0001`.
   - The 14 rows marked `*` have `|t|` from 7.35 to 13.94 (mean `11.13 ± 2.29`), and the 32 rows
     marked `**` have `|t|` from 7.33 to 14.09 (mean `11.13 ± 2.38`).
   - The smallest `|t|` in the table (`t = −7.33`, row 32) is marked `**` (`p < 0.0001`), whereas
     `t = −13.94` (row 39), `−13.82` (row 24), `−13.21` (row 23) and `−12.97` (row 1) are marked
     `*` (`p < 0.001`). Within a single frequency band and direction, smaller `|t|` values carry
     more stars than larger ones: in `delta` direction 1, source 1 (`t = −12.97`) is `*` while
     source 3 (`t = −8.01`) is `**`; in `gamma` direction 1, source 2 (`t = −9.38`) is `**` while
     source 3 (`t = −13.94`) is `*`.
   - For a two-sample *t*-test on 17 HC and 17 MCI participants (`df = 32`), `|t| = 7.33` gives
     two-tailed `p = 2.47 × 10⁻⁸` (`1.14 × 10⁻⁶` after Bonferroni correction across 46 tests), so
     every row would satisfy `p < 0.0001`.
   - Rather than tracking `|t|`, the `*` and `**` labels form 6 contiguous runs down the 46 rows:
     row 1 (`*`, 1 row), rows 2–21 (`**`, 20 rows), rows 22–30 (`*`, 9 rows), rows 31–38 (`**`,
     8 rows), rows 39–42 (`*`, 4 rows) and rows 43–46 (`**`, 4 rows).
2. **Table 3 reports large group differences in bands where Table 2C and the text report none.**
   - Under "EEG: Directed Source Coherence (RPDC)", the text summarizes Table 2C (`(C) RPDC (mean ±
     std)`): `"As summarized in Table 2C, the mean directed coherence (across all sources) for
     alpha (p = 0.002, t = 4.5) and beta (p = 0.002, t = 4.4) showed significant differences
     between the two groups. In contrast, delta, theta and gamma did not show any significant
     differences between the two groups."` In Table 2C, global RPDC is `0.17 ± 0.03` (MCI) vs
     `0.18 ± 0.03` (HC) in `delta`, `0.17 ± 0.04` (MCI) vs `0.16 ± 0.03` (HC) in `theta` (where
     the MCI mean exceeds the HC mean), and `0.13 ± 0.03` (MCI) vs `0.13 ± 0.02` (HC) in `gamma`
     (equal group means).
   - In Table 3, every source and direction across all five bands—including all 6 rows of `delta`
     (mean `t = −11.29`), all 10 rows of `theta` (mean `t = −11.61`) and all 10 rows of `gamma`
     (mean `t = −10.74`)—has `t` between `−14.09` and `−7.33` (`HC > MCI`, `p < 0.001` or
     `p < 0.0001`), with mean `|t|` larger in `delta`, `theta` and `gamma` than in `beta`
     (mean `t = −9.94`).
   - Likewise, the text and Figure 2 describe `"more unidirectional connections in the MCI than in
     the HC group"`, whereas Table 3 reports significant group differences in both directions
     (`Direction = 1` and `Direction = −1`) for every source in all five bands.
3. **The main text quotes two of the generated values from Table 3.**
   - In "Results" ("EEG: Directed Source Coherence (RPDC)"), the text states: `"Specifically, the
     difference in the mean information flow of source 1 to source 2 and 3 was significant
     (p < 0.001, t = 12.97), i.e., weaker for MCI than HC. Additionally, the mean information flow
     from source 2 and 3 to source 1 was weaker in MCI than in HC than MCI (p < 0.00,
     t = −13.68)."`
   - Those two numbers match row 1 (`−12.97`, `−7.1 − 7.2 × 0.814724`, draw 1) and row 4
     (`−13.68`, `−7.1 − 7.2 × 0.913376`, draw 4) of Table 3.
4. **Other reporting discrepancies in Table 1.**
   - Table 1 ("Demographics") lists `Size = 17` for both HC and MCI, but `Sex` as `"13 M/5 F"`
     (`13 + 5 = 18`) in both groups.
   - Table 1 prints MCI `MMSE (0–30)` as `"28.41 (0.5)"` with `Statistic = 0.002`, whereas the
     "Demographics" text reports `"HC (29.6, SD: 0.6) than for MCI (mean: 28.4, SD: 1.4)"` with
     `t = 3.4, p = 0.0012` (using SD 1.4 gives two-sample `t = 3.36, p = 0.0020`; using SD 0.5
     gives `t = 6.55, p = 2.26 × 10⁻⁷`).

## Not explained

- **The `p-value` column of Table 3 (`*` vs `**`).** The 14 `*` and 32 `**` entries are neither a
  threshold function of `t-value` nor reproduced by the seed-5489 stream; they appear in 6
  contiguous runs down the table.
- **Tables 1 and 2, and Figures 1–4.** None of the summary statistics in Tables 1 and 2 or the
  values in the text and figures are reproduced by any indexed generator or seed (`rngdetect`:
  1,104 seeds × 24 generator families).
- **How the generated values entered Table 3 and the text.** A placeholder column created in a
  fresh MATLAB session while preparing the manuscript and left in Table 3—with two of its cells
  then quoted in the text—would fit the stream starting at draw 1 (`offset 0`).

## Open checks

- Check with the authors and the journal for the underlying per-source RPDC test statistics and
  how Table 3 was assembled.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Gemini 4 Argon, Google Antigravity); `replay.py` fails unless every
published cell is reproduced.

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 3, column 't-value' | `np.random.seed(5489)`, then `-7.1 + -7.2 * np.random.random_sample(46)` | `rng('default')`, then `-7.1 + -7.2 * rand(46, 1)` | 0–45 | 46 of 46 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table3.csv` | the published values of Table 3, transcribed with the paper's column names |
| `replay.py` | regenerates the values with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` and `mt19937_seed5489_state.txt` | the same recipe in MATLAB or GNU Octave |
| `checks.py` | internal-consistency checks on Tables 1–3 and the text that need no generator |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `requirements.txt` | Python packages (`numpy`, `scipy`) |
| `sources/` | the article XML and PDF kept for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

    pip install -r requirements.txt
    python replay.py
    python checks.py
    octave --no-gui --quiet replay.m
    cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m

**Funding stated** (Funding). "This study was made possible by “Swiss National Science Foundation” grants 33CM30_124111, 33CM30_140335 and 320030_125378. Support from the “Deutsche Forschungsgemeinschaft” (DFG, SFB 855) is gratefully acknowledged. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
