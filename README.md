# Reproducing data in "Bot fit: A novel approach to assessing lower limb muscular strength" with a random number generator

**Summary**

- In S4 File (`kneeup_correction.csv`, the data behind Fig 6A), the knee-up angles of subjects 16-25 are reproduced by NumPy's legacy generator, seed 42: **15 of 20** cells (8 "original", 7 "new") equal the generated value at the printed two decimals.
- The recipe has no fitted parameters: `np.random.normal(mean, std, 10)` for each column, where the mean and `np.std` are those of the published angles of subjects 1-15 in that column, original column drawn first (stream positions 0-9), then the new column (10-19).
- The other 5 of the 20 cells differ from the generated value by one unit of the last digit (0.0055 to 0.0097). They are not explained.
- The paper describes the data as measured ("A total of 25 participants...") and does not say any value was simulated or generated. Fig 6A's printed means and SDs are those of all 25 rows, so the 10 generated rows are inside the figure.

## Paper

Kang B., Kim D., Lee C., Kim D., Lee H.-J., Lee D., Kim Y., Jeon H.-G., Jung K. "Bot fit: A novel
approach to assessing lower limb muscular strength." *PLOS One* 2026; 21(3): e0339187.
[doi:10.1371/journal.pone.0339187](https://doi.org/10.1371/journal.pone.0339187) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13021169).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

S4 File, `pone.0339187.s004.xlsx` (Sheet1), transcribed to `kneeup_correction.csv`: 25 subjects (`sub1`-`sub25`)
with an "angle" and a "count" for an "original" and a "new" knee-up trial (sheet rows 3-27; rows 28-29 are
`AVERAGE` and `STDEV.S` formulas). The caption: "Processed knee-up exercise data used in the analysis presented in Fig 6,
including raw and corrected repetitions and angle measurements derived from the raw joint angle data." (Supporting
information). The Data Availability statement lists "(4) kneeup_correction.csv , containing processed knee-up exercise data
underlying Figure 6". Fig 6 caption: "Comparison of the number of repetitions and exercise angles before and after angle
correction during a 45-second knee-up protocol at 132 bpm." The Results say: "Fig 6A shows the results of the hip-joint angles
measurable by Bot Fit, observed by the researcher from the subject’s side before and after providing correction guidance."
The abstract: "A total of 25 participants underwent baseline strength assessments".

## Finding

```python
import numpy as np
rs = np.random.RandomState(42)                      # np.random.seed(42)
orig_16_25 = rs.normal(orig[:15].mean(), orig[:15].std(), 10)   # "original" angle, sub16-sub25
new_16_25  = rs.normal(new[:15].mean(),  new[:15].std(),  10)   # "new" angle, sub16-sub25
# orig, new: the 25 published angles of each column; printed to two decimals
```

- **Cells.** `original` angle: 8 of the 8 claimed cells of sub16-sub25; `new` angle: 7 of 7. Mean and SD of subjects 1-15:
  66.8933 and 20.1203 (original), 87.3660 and 7.1606 (new). Values are normal draws, about 57-99 (original) and 74-90 (new).
- **Subjects 1-15** (rows 3-17) were not found in any generator, and neither were the count columns (see `screen/`).
- **Derived columns:** none; the angle columns are drawn directly. `original` and `new` use separate blocks of one stream.
- The paper does not say the values were simulated, generated or imputed.

`python replay.py` regenerates the cells, writes `compare.csv` and prints (exit code 0):

    original_angle  subjects 16-25: 8 of 8 claimed cells reproduced
    new_angle       subjects 16-25: 7 of 7 claimed cells reproduced

    15 of 15 claimed cells reproduced (5 further cells differ by one unit of the last digit and are not claimed).

## Published vs generated values

From `compare.csv`. "generated (2 dp)" is the exact draw rounded as printed; ≠ marks the five cells not reproduced.

<table>
<tr><th rowspan="2">index</th><th rowspan="2">sheet row</th><th colspan="3">original, angle</th><th colspan="3">new, angle</th></tr>
<tr><th>published</th><th>generated (2 dp)</th><th>generated (exact)</th><th>published</th><th>generated (2 dp)</th><th>generated (exact)</th></tr>
<tr><td>sub16</td><td>18</td><td>76.89</td><td>76.89</td><td>76.8874</td><td>84.05</td><td>84.05</td><td>84.0476</td></tr>
<tr><td>sub17</td><td>19</td><td>64.12</td><td>64.11 ≠</td><td>64.1114</td><td>84.03</td><td>84.03</td><td>84.0311</td></tr>
<tr><td>sub18</td><td>20</td><td>79.93</td><td>79.93</td><td>79.9250</td><td>89.09</td><td>89.10 ≠</td><td>89.0986</td></tr>
<tr><td>sub19</td><td>21</td><td>97.53</td><td>97.54 ≠</td><td>97.5371</td><td>73.67</td><td>73.67</td><td>73.6657</td></tr>
<tr><td>sub20</td><td>22</td><td>62.18</td><td>62.18</td><td>62.1821</td><td>75.02</td><td>75.01 ≠</td><td>75.0145</td></tr>
<tr><td>sub21</td><td>23</td><td>62.18</td><td>62.18</td><td>62.1824</td><td>83.33</td><td>83.34 ≠</td><td>83.3397</td></tr>
<tr><td>sub22</td><td>24</td><td>98.67</td><td>98.67</td><td>98.6676</td><td>80.11</td><td>80.11</td><td>80.1135</td></tr>
<tr><td>sub23</td><td>25</td><td>82.33</td><td>82.33</td><td>82.3343</td><td>89.62</td><td>89.62</td><td>89.6162</td></tr>
<tr><td>sub24</td><td>26</td><td>57.45</td><td>57.45</td><td>57.4474</td><td>80.86</td><td>80.86</td><td>80.8640</td></tr>
<tr><td>sub25</td><td>27</td><td>77.81</td><td>77.81</td><td>77.8098</td><td>77.25</td><td>77.25</td><td>77.2530</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Near-misses.** With the recipe, 8 of 10 original and 7 of 10 new cells equal the generated value at two decimals; the other five
   differ by 0.0055-0.0097 (a rounding to two decimals cannot differ by more than 0.005). All 20 are within 0.0097.
2. **No better map.** Using the sample SD (n-1) instead of `np.std` reproduces 0 of 10 cells in each column. A freely fitted
   `a + b*draw` cannot reproduce all ten in either column (smallest possible maximum miss 0.0056 and 0.0071, against 0.005);
   the best one map manages is 9 of 10 (original) and 8 of 10 (new).
3. **Fig 6A uses all 25 rows.** The printed labels are 100.5 ± 9.5 reps and 70.5 ± 18.4° (before), 95.5 ± 7.2 reps and
   85.1 ± 7.0° (after). The sheet gives, with SD divisor n: angle 70.4996 ± 18.4003 and 85.1008 ± 6.9989; counts 100.56 ± 9.50 and
   95.56 ± 7.27 (the count labels are 0.06-0.07 lower). Over subjects 1-15 only, the angle bars would read 66.9 ± 20.1 and 87.4 ± 7.2.
   The sheet's own `std` row (`STDEV.S`, divisor n-1) gives 18.78 and 7.14 for the angles.
4. **Counts.** Subjects 16-25: original and new count correlate at r = 0.9991, and new = 0.90 × original + 6.80 within ±0.50
   for all ten; 10 of the 15 counts of subjects 1-15 also lie within ±0.5 of that line. The screen found the counts in no generator.
5. **Repeated values.** `sub11` and `sub13` have identical original and new angle (65.61, 78.74) with different counts. The two equal
   62.18 values (sub20, sub21) correspond to draws 1.6e-05 SD apart.
6. **Screen output** (`screen/out/`): of 8 columns tested, only the angle columns over all 25 rows hit; none for the angles of subjects 1-15
   or any count column.

## Not explained

- **The five near-miss cells** (sub17 and sub19 original; sub18, sub20 and sub21 new). The sample SD and freely fitted maps do not
  reproduce all 20 cells (observation 2). Possible neutral explanations: the mean and SD were taken from unrounded values of rows 1-15, or the draws were
  adjusted after generation. Neither can be tested without the authors' code.
- **Why rows 16-25.** The sheet gives no sign of how or why only these rows follow the recipe.
- **Whether subjects 1-15 are measured values.** No generator matched them; that is not evidence of how they were obtained.

## Open checks

- **S3 File** (`angle_data.zip`, raw left/right joint-angle series for `sub1`-`sub25`) is in `sources/` but was not compared with S4:
  the paper does not say how an S4 angle is computed from it.
- The generation mean/SD may come from unrounded data; the authors' code would show.
- An earlier related paper by the first author exists (Kang et al., *Frontiers in Bioengineering and Biotechnology* 2024, doi:10.3389/fbioe.2024.1431015, 30 participants, knee-ups among the exercises). It was not downloaded or compared.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- NumPy's legacy `RandomState.normal(loc, scale, n)` is `loc + scale * standard_normal(n)`, built from the polar method in pairs; 10 draws
  are 5 pairs, so the second call starts on a pair boundary at stream position 10. The detector's name for this is
  `numpy_legacy:normal:even`, seed 42.
- Matching is on rounding to two decimals: a cell is reproduced if |published - generated| ≤ 0.005.
- The generator-details table below lists the screen's own fits (`a + b*draw` with `a`, `b` fitted to the published cells, over both the 10 "original" and 10 "new" values), which reproduce 6 of 10 and 4 of 9 cells at two decimals. `replay.py` instead uses the mean and SD of subjects 1-15 and reproduces 8 of 10 and 7 of 10 (15 claimed); the kit's own `replay.py` therefore exits non-zero.
- This stream is not MATLAB's `randn` or R's `rnorm`, so there is no `replay.m` or `replay.R`.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0339187.s004.xlsx [Sheet1], column 'original' | `np.random.seed(42)`, then `np.random.normal(66.89591199153236, 20.117611903027584, 10)` | — | 0–9 | 6 of 10 |
| F1B2 | pone.0339187.s004.xlsx [Sheet1], column 'new' | `np.random.seed(42)`, then `np.random.normal(87.36295820294285, 7.15979276706859, 20)` | — | 10–19 | 4 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `kneeup_correction.csv` | S4 File transcribed (Sheet1, rows 3-27) |
| `replay.py` | regenerates the 20 cells with NumPy, compares, writes `compare.csv` |
| `checks.py` | the supporting observations above |
| `compare.csv` | published, generated and difference for subjects 16-25 |
| `screen/` | the screen input and its saved output |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | downloaded S1-S4 Files (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding Statement). "The authors declare that financial support was received for the research, authorship, and/or publication of this article. This study was supported by Samsung Electronics, Republic of Korea. Additional support was provided by the National Research Foundation of Korea (NRF), funded by the Korean government (MSIT) (Grant No. 2020R1A2B5B01002395), and by the Korea Institute for Advancement of Technology (KIAT), funded by the Korean government (MOTIE) (Grant No. P0020535, The Competency Development Program for Industry Specialists). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
