# MegNIST: key findings, paper vs data and code

Paper: Kwon, Somaiya, Elvers, Mantegna, Camera, Braeutigam, Woolrich, and Parker
Jones, "MegNIST, A Benchmark for Non-Invasive Inner Speech Decoding",
arXiv:2611.21399v1 ([meg.pdf](meg.pdf)). Data: `pnpl/MegNIST` on Hugging Face
and `neural-processing-lab/megnist-paper` + `neural-processing-lab/pnpl` on
GitHub, checked 2026-12-11.

The checks come from three remote verification passes (no 63.4 GB bulk download):

| What was checked | How | Script | Result file |
|---|---|---|---|
| File list and byte sizes of `pnpl/MegNIST` (156 files, 63.40 GB) | HF tree API | [../src/ref/meg_inventory.py](../src/ref/meg_inventory.py) | [../results/inventory.json](../results/inventory.json) |
| All 12 runs' BIDS metadata (`meg.json`, `channels.tsv`, `events.tsv`, `bad_channels.json`, `headpos/*.csv`, `participants.tsv`, `dataset_description.json`, `sensor_xyz.json`) | Public HTTPS raw fetches | [../src/ref/meg_verify.py](../src/ref/meg_verify.py) | [../results/reference_verify.json](../results/reference_verify.json) |
| Paper-repo artifacts (`all_architectures.pkl`, `pfi.npz`, `preprocess.py`, `serialise.py`, `run_hyperparameter_search.py`, `MegNIST_analysis.ipynb`) and `pnpl` loader | Public HTTPS raw fetches | [../src/ref/meg_verify.py](../src/ref/meg_verify.py) | [../results/reference_verify.json](../results/reference_verify.json) |

## 1. Reproduced

| Paper | Data / Code | Verdict |
|---|---|---|
| 4 sessions × 3 runs = 12 runs (`sub-0`, `ses-1..4`, `run-1..3`) | All 12 runs present in BIDS `sub-0/` and `derivatives/preproc/` | reproduced |
| 1,000 digit trials per run (100 per digit 0–9) + 10 catch (`button`) trials | Exact in all 12 `events.tsv` files (1,010 `event/rest` markers per run) | reproduced |
| 306 MEG channels (102 magnetometers + 204 planar gradiometers), 2 EOG, 1 ECG, 1 trigger, 5 HPI coils (295, 307, 314, 321, 328 Hz), 1,000 Hz raw, 50 Hz mains | Confirmed in all 12 `meg.json` and `channels.tsv` files; `sensor_xyz.json` has 306 3D positions | reproduced |
| Session 1 run 3 split across `split-01` (2.15 GB) and `split-02` (25.6 MB) | Confirmed in HF tree and `sub-0_ses-1_scans.tsv` | reproduced |
| Serialised split sizes (`train.h5` 10,000, `val.h5` 1,000, `test.h5` 1,000) as float32 `(N, 306, 250)` | `val.h5` and `test.h5` are 306,025,562 B (`1000×306×250×4 = 306,000,000` B + 25.6 KB metadata); `train.h5` is 3,060,061,562 B | reproduced (by size and `serialise.py`) |
| `H=1024` selected by mean validation accuracy (`26.8 ± 0.8%`), test `22.6 ± 0.8%` | `all_architectures.pkl`: `H=1024` val `26.80 ± 0.74%` (pop SD) / `0.78%` (sample SD), test `22.57 ± 0.73%` / `0.77%` | reproduced |
| Representative seed 47 (`val=27.1%`, `test=22.6%`) selected via validation-median then test-median tiebreaker | Confirmed in `all_architectures.pkl`: 4 seeds tie at `0.15` from val median `26.95%` (44, 45, 47, 48); seed 47 (`22.6%`) is closest to test median `22.50%` | reproduced |
| `pnpl.datasets.MegNIST` loader and `DigitClassification` task | Present in `neural-processing-lab/pnpl` pointing to `pnpl/MegNIST` | reproduced |

## 2. Inconsistencies and discrepancies (paper vs data and code)

**I-1. `H=512` edges out `H=1024` on mean test accuracy, and `all_architectures.pkl` is missing 8 of 10 `H=2048` train accuracies.**
From `all_architectures.pkl` in `neural-processing-lab/megnist-paper`:

| Hidden size | Train mean (%) (`n`) | Val mean ± SD (%) | Test mean ± SD (%) |
|---|---|---|---|
| 32 | 89.42 (10) | 26.10 ± 0.83 | 21.32 ± 0.92 |
| 64 | 90.35 (10) | 25.90 ± 0.66 | 21.79 ± 1.59 |
| 128 | 89.60 (10) | 25.64 ± 0.74 | 21.72 ± 1.56 |
| 256 | 92.98 (10) | 26.38 ± 0.70 | 22.34 ± 1.02 |
| **512** | 92.96 (10) | 26.64 ± 0.73 | **22.64 ± 0.78** |
| **1024** | 93.40 (10) | **26.80 ± 0.74** | 22.57 ± 0.73 |
| 2048 | 92.96 (**2**) | 26.39 ± 0.59 | 22.48 ± 1.32 |

- `H=1024` legitimately wins model selection on validation accuracy (`26.80%` vs `26.64%`), but `H=512` achieves a higher mean test accuracy (`22.64%` vs `22.57%`) with half the parameters.
- `train_accuracies[2048]` in the released pickle holds only 2 entries (`[88.29, 97.62]`) instead of 10, though `val_accuracies[2048]` and `test_accuracies[2048]` have all 10 seeds.

**I-2. PFI cache (`results/pfi.npz`) vs paper §4.4 / Figure 7 and `MegNIST_analysis.ipynb`.**
- **Split mismatch:** `results/pfi.npz` records `baseline_acc = 22.6%` (the seed-47 **test** accuracy), whereas `MegNIST_analysis.ipynb` Cell 18/19 runs fresh PFI recomputations on **`val.h5`** (`paths["val"]`, where seed 47 scores `27.1%`). Paper §4.4 does not state which split PFI uses.
- **Peak drop:** `pfi.npz` has `peak_importance = 4.67%` (not `4.8%` as stated in the Figure 7 caption).
- **Time-axis offset:** `pfi.npz` stores `time_ms` as `0..996` ms (`peak_time_ms = 292` ms), and `MegNIST_analysis.ipynb` Cell 19 applies `PAPER_TIME_OFFSET_MS = -50.0` ("Historical plotting convention: the cached temporal axis was shifted by 50 ms when the manuscript figure was made") to obtain the manuscript's `242` ms peak.

**I-3. Figure 8 colorbar unit mismatch (`fT/cm` vs `T/m`).**
- Paper Figure 8 prints `RMS activity (fT/cm)` with scale `0..6` × `1e-12`.
- `MegNIST_analysis.ipynb` Cell 21–22 notes: "MNE stores planar-gradiometer data internally in **T/m**. The plot therefore keeps those numerical values in T/m; the Figure 8 colourbar in the manuscript should use the same unit." (`6e-12 T/m = 60 fT/cm`, not `6e-12 fT/cm`).
- Cell 22 also hardcodes `BAD_CHANNELS = ["MEG0911", "MEG0912", "MEG0913", "MEG0921", "MEG0922", "MEG0923", "MEG1411"]`, adding `MEG1411` which is not in `ses-4 run-3`'s `bad_channels.json` (`MEG0911–0923` only).

**I-4. Figure 6 notebook `NameError` and seed-label mismatch.**
- In `MegNIST_analysis.ipynb` Cell 17, line 786 assigns `percentile_99 = float(np.percentile(null_accs, 99))`, while the print and save lines reference `threshold_99` (undefined in that cell). It also uses `np.random.default_rng(47)` while saving `figure6_permutation_test_seed42.npz`.

**I-5. Bad-channel spike in Session 4 (validation and test splits).**
From `derivatives/preproc/sub-0/ses-*/meg/*_bad_channels.json`:
- Sessions 1–3 have **1–4** bad channels per run (`MEG1412, MEG1413` in ses-1; `MEG1443` ± `MEG0921/0922/2211/0821/2011` in ses-2–3).
- Session 4 (`run-1` train, `run-2` **val**, `run-3` **test**) has **5, 6, and 6** bad channels respectively, knocking out two entire sensor triplets (`MEG0911, MEG0912, MEG0913, MEG0921, MEG0922, MEG0923`) in both validation and test runs. All bad channels are interpolated via Maxwell SSS prior to epoching.

**I-6. First-trial and post-break stimulus duration anomaly in all 12 `events.tsv` files.**
- Paper §2.4 states each trial has 750 ms digit presentation + 750 ms rest.
- Across all 12 runs, 1,008 of 1,010 trials follow a ~0.75 s stimulus-to-rest interval, but the **first trial after instructions (`trial_index=0`)** and the **first trial after the halfway break (`trial_index=505`)** consistently show a shorter stimulus-to-`event/rest` gap of **0.396–0.544 s** (e.g., `ses-1 run-1`: `0.496 s` and `0.500 s`; `ses-4 run-3`: `0.484 s` and `0.532 s`). (Also in `ses-1 run-1`, catch trial `63` has `0.724 s`.) Note: `ses-1 run-3` and `ses-4 run-3` lack `event/instructions` at run start (starting with `event/thanks` at the end instead), and `ses-4 run-3` starts with a `button` catch trial at `trial_index=0`.

**I-7. Hugging Face repository contents vs Paper Figures 3 & 4 and BIDS hygiene.**
- Total HF size is **63.40 GB** (59.05 GiB, 156 files).
- **Undocumented files on HF:** `derivatives/models/best_model_seed43.pth` and `best_model_seed47.pth` (313.4 MB each; not in Figure 4, and the notebook pulls `baseline_model_seed47.pth` from GitHub release `v1.0` instead); 12 `*_eve.fif` files in `derivatives/preproc/`; and `sub-0_ses-1_task-MegNIST_run-3_proc-bads+headpos+sss_meg-1.fif` (85.7 MB split continuation).
- **AppleDouble artifact:** `sub-0/ses-3/meg/._sub-0_ses-3_task-MegNIST_run-2_events.tsv` (4,096 B) is committed inside the BIDS tree.
- **Session 2 EMG naming:** §2.2 refers to "(session 2, runs 4–6)"; in BIDS these are `ses-2/meg/run-1..3` (global runs 4–6 of 12). Confirmed: `EMGChannelCount = 1` (323 channels in `channels.tsv`) in `ses-2` only, `0` (322 channels) in `ses-1, 3, 4`.
- **`participants.tsv` anonymisation:** all demographic columns (`age, sex, hand, weight, height`) are `n/a` in `participants.tsv`, whereas §2.1 reports a right-handed male volunteer.

**I-8. Preprocessing code vs Listing 2 and `pnpl` standardisation.**
- `preprocess.py` loads cached `derivatives/preproc/headpos/*.csv` rather than calling `compute_chpi_*`/`compute_head_pos` inline, calls `raw.resample(sfreq=250)` with manual `250/1000` event scaling instead of Listing 2's `raw.resample(250, events=events)`, and omits `return_scores=True`. It also writes `*_events.tsv` under `derivatives/preproc/`, which are not shipped on HF.
- `pnpl.datasets.MegNIST` defaults to `standardize=False`; its `standardize=True` mode performs **channel-wise** z-scoring (306 means/stds, clipped at `±10.0`), whereas the paper MLP uses **feature-wise** Welford z-scoring (76,500 means/stds, unclipped).

## 3. Baseline generalisation profile

From `all_architectures.pkl` (`H=1024`, 10 seeds):
- Mean training accuracy: **93.40%** (seed 47: `91.59%`).
- Mean validation accuracy: **26.80 ± 0.74%** (seed 47: `27.10%`).
- Mean test accuracy: **22.57 ± 0.73%** (seed 47: `22.60%`).
- The MLP exhibits a ~70.8 pp train-to-test generalisation gap and a 4.23 pp drop from validation (`ses-4 run-2`) to test (`ses-4 run-3`), reflecting both single-layer capacity memorisation and cross-run non-stationarity.

## 4. Not checkable without downloading bulk FIF/H5 tensors

- Direct HDF5 array values (e.g. NaN/Inf scan, exact numerical equality of `train.h5`/`val.h5`/`test.h5` tensors against `bads+headpos+sss+notch+bp+ds_epo.fif`, and exact verification of `bad_channels_by_run` HDF5 attributes) require downloading the 3.67 GB serialised HDF5 files or 59.1 GB BIDS/preproc `.fif` files.
- Retraining all 70 MLP runs (7 hidden sizes × 10 seeds) and running within-run standardisation (`RUN_WITHIN_RUN_CHECK = True`) require local `train.h5` and PyTorch training time.
