# Concept: preprocessing, serialisation, and standardisation

Sources: `preprocess.py`, `serialise.py`, `run_hyperparameter_search.py`, and
`MegNIST_analysis.ipynb` in `neural-processing-lab/megnist-paper`, plus
`pnpl/datasets/megnist/dataset.py` in `neural-processing-lab/pnpl`.

## Pipeline (`preprocess.py` vs Paper Listing 2)

1. Load raw `.fif` (1,000 Hz) and extract `STI101` events (`min_duration=0.005`, `mask=255`).
2. Load cached head positions from `derivatives/preproc/headpos/*.csv` via `mne.chpi.read_head_pos`.
3. Detect noisy/flat channels with `find_bad_channels_maxwell` (`h_freq=40`, `sss_cal.dat`, `ct_sparse.fif`).
4. Apply non-extended Maxwell SSS (`origin='auto'`, `coord_frame='head'`, `destination=(0, 0, 0.04)`) → saves `*_proc-bads+headpos+sss_meg.fif`.
5. Notch filter (`[50, 100]` Hz), Butterworth bandpass (`0.1–125` Hz), downsample to `250` Hz → saves `*_proc-bads+headpos+sss+notch+bp+ds_meg.fif`.
6. Scale event sample indices manually by `250 / original_sfreq`, epoch `[-0.050, 0.950]` s with `baseline=None`, `reject_by_annotation=False`, crop `tmax=epochs.times[-2]` (250 samples), `pick('meg')` → saves `*_epo.fif` and `*_eve.fif`.

**Code vs Listing 2 differences (I-8):**
- Paper Listings 1–2 show inline `compute_chpi_*`/`compute_head_pos`,
  `return_scores=True`, and `raw, events = raw.resample(250, events=events)`.
  `preprocess.py` uses cached `headpos/*.csv`, omits `return_scores=True`, and
  scales event samples manually after `raw.resample(sfreq=250)`.
- `preprocess.py` writes `derivatives/preproc/sub-0/ses-*/meg/*_events.tsv`
  locally, which are absent on Hugging Face (HF instead ships `*_eve.fif`,
  omitted from Paper Figure 4).

## Serialisation (`serialise.py`)

- **Run splits:** Train = runs 1–10 (`ses-1..3` + `ses-4 run-1`), Val = run 11
  (`ses-4 run-2`), Test = run 12 (`ses-4 run-3`).
- Filters out `button` (code 20), maps codes `10..19` → labels `0..9`, converts
  `float64` epochs to `float32` (`(N, 306, 250)`), and writes HDF5 files
  (`train.h5` 3.06 GB, `val.h5` 306 MB, `test.h5` 306 MB).

## Standardisation: paper baseline vs `pnpl` loader (I-8)

- **Paper baseline (`run_hyperparameter_search.py` / `MegNIST_analysis.ipynb`):**
  sequential Welford mean and population std (`sqrt(M2 / count)`) over the
  10,000 training trials for every **channel × timepoint feature** (`306 × 250
  = 76,500` stats), applied in `float64` then cast to `float32`, unclipped.
- **`pnpl.datasets.MegNIST`:** defaults to `standardize=False`. When
  `standardize=True`, `StandardizationMixin` computes **channel-wise**
  mean/std (`306` stats pooled across timepoints) and clips to `[-10.0, 10.0]`
  by default. If `channel_means`/`channel_stds` are omitted on `val`/`test`,
  `pnpl` fits them on that partition itself.

Related: [source-serialised-h5.md](source-serialised-h5.md),
[source-paper-repo.md](source-paper-repo.md).
