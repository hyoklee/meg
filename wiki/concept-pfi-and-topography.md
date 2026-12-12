# Concept: permutation significance, PFI, and topographies

Sources: `doc/meg.pdf` (§4.3–4.4, Figs. 6–8), `MegNIST_analysis.ipynb` (Cells
16–22), and `results/pfi.npz` checked by
[../src/ref/meg_verify.py](../src/ref/meg_verify.py) →
[../results/reference_verify.json](../results/reference_verify.json).

## Figure 6: Label-permutation test

- **Method:** Seed 47 test predictions held fixed; 1,000 test labels permuted
  100,000 times (`np.random.default_rng(47)`). Observed `22.6%` yields `+1`
  corrected `p = 1/100001 ≈ 1.0e-5`, against chance `10.0%`, null 99th
  percentile `12.2%`, and critical value `12.3%` (`α=0.01`).
- **Notebook bug (I-4):** Cell 17 assigns `percentile_99 = float(np.percentile(null_accs, 99))`,
  then prints and saves `threshold_99` (undefined → `NameError`), and writes
  `figure6_permutation_test_seed42.npz` despite using RNG seed `47`.

## Figure 7: Temporal PFI (`results/pfi.npz`)

- **Method:** Sliding `100 ms` (`±50 ms`, 25-sample) window across the 250
  timepoints, permuting sensors within each window across `10` repeats;
  one-sided one-sample *t*-test with Bonferroni threshold `0.05 / 250 = 2.0e-4`.
- **Cache vs paper and notebook discrepancies (I-2):**
  - `results/pfi.npz` stores `baseline_acc = 22.6%` (the seed-47 **test**
    accuracy), whereas `MegNIST_analysis.ipynb` (`RECOMPUTE_PFI=True`) reruns
    PFI on **`val.h5`** (`paths["val"]`, where seed 47 scores `27.1%`). Paper
    §4.4 does not state which split was used.
  - `pfi.npz` has `peak_importance = 4.67%` (mean drop), whereas the Figure 7
    caption states `4.8%` drop (notebook asserts `np.isclose(..., 4.8, atol=0.15)`).
  - `pfi.npz` stores `time_ms` as `0..996` ms (`peak_time_ms = 292` ms), and
    Cell 19 applies `PAPER_TIME_OFFSET_MS = -50.0` ("Historical plotting
    convention") so the peak lands at `242` ms.

## Figure 8: Planar-gradiometer RMS topographies

- **Method:** Unstandardised `test.h5` (1,000 epochs), baseline-corrected
  `[-50, 0]` ms, averaged across trials, planar gradiometers (`pick("grad")`),
  local RMS over `±25 ms` around 100, 170, 242, 400, and 580 ms.
- **Unit mismatch & bad channels (I-3):** Paper Figure 8 prints `RMS activity
  (fT/cm)` with scale `0..6 × 1e-12`, whereas Cell 21–22 keeps MNE's native
  **`T/m`** values (`6e-12 T/m = 60 fT/cm`). Cell 22 also hardcodes `MEG1411`
  in `BAD_CHANNELS` alongside `MEG0911–0923`, though `MEG1411` is not in
  `ses-4 run-3`'s `bad_channels.json`.

Related: [concept-baseline-mlp.md](concept-baseline-mlp.md),
[concept-bids-and-bad-channels.md](concept-bids-and-bad-channels.md).
