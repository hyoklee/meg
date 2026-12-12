# Overview: MegNIST, paper vs data and code

**The dataset.** MegNIST (arXiv:2611.21399v1, [../doc/meg.pdf](../doc/meg.pdf))
is a single-participant (`sub-0`) magnetoencephalography (MEG) benchmark for
10-class inner-speech digit decoding (digits 0–9), recorded on a 306-channel
MEGIN Triux Neo system at OHBA (University of Oxford) across 4 sessions × 3 runs
= 12 runs (12,000 digit trials, 1,000 per run). Hugging Face (`pnpl/MegNIST`)
holds **156 files, 63.40 GB (59.05 GiB)** covering raw BIDS `.fif` recordings,
three stages of MNE preprocessing derivatives, and ML-ready float32 HDF5
splits (`train.h5` 10,000 trials, `val.h5` 1,000 trials, `test.h5` 1,000
trials).
- Every HF file entry and all 12 runs' BIDS metadata (`meg.json`,
  `channels.tsv`, `events.tsv`, `bad_channels.json`, `headpos/*.csv`) were
  checked remotely.
- All code and released numeric caches in `neural-processing-lab/megnist-paper`
  (`preprocess.py`, `serialise.py`, `run_hyperparameter_search.py`,
  `MegNIST_analysis.ipynb`, `all_architectures.pkl`, `pfi.npz`) and
  `neural-processing-lab/pnpl` were inspected.
- Report: [../doc/meg_key_findings.md](../doc/meg_key_findings.md).

**What reproduces:** 12 runs × (1,000 digit trials evenly balanced at 100/digit
+ 10 `button` catch trials + 1,010 `event/rest`), 306 MEG channels (102 mag +
204 grad) at 1,000 Hz raw / 250 Hz downsampled, ses-1 run-3 split files,
contiguous float32 HDF5 split sizes (`3.06 GB` / `306 MB` / `306 MB`), `H=1024`
selection by mean validation accuracy (`26.80 ± 0.74%`, test `22.57 ± 0.73%`),
and seed 47 (`27.1%` val, `22.6%` test) selection via validation-median /
test-median tiebreak.

**What does not ([concept-paper-vs-data.md](concept-paper-vs-data.md)):**
- `H=512` (`22.64%`) edges out `H=1024` (`22.57%`) on mean test accuracy, and
  `all_architectures.pkl` drops 8 of 10 `H=2048` `train_accuracies`.
- `results/pfi.npz` stores `baseline_acc = 22.6%` (test) and `peak_importance =
  4.67%` at `292 ms`, whereas `MegNIST_analysis.ipynb` reruns PFI on `val.h5`
  and shifts `time_ms` by `-50 ms` (`242 ms`; paper caption states `4.8%`).
- Figure 8 prints `fT/cm` on the colorbar while the notebook keeps MNE native
  `T/m` values and hardcodes `MEG1411` in `BAD_CHANNELS`.
- `MegNIST_analysis.ipynb` Cell 17 raises a `NameError` on `threshold_99`.
- Session 4 (`val`/`test`) jumps to 5–6 bad channels per run (`MEG0911–0923`,
  two full triplets) vs 1–4 in Sessions 1–3.
- All 12 `events.tsv` files have a `0.396–0.544 s` stimulus-to-rest gap on
  trial 0 and post-break trial 505 instead of `0.75 s`.
- HF hosts undocumented `best_model_seed43.pth`/`seed47.pth`, 12 `*_eve.fif`
  files, and a macOS `._*` AppleDouble file in `sub-0/ses-3/meg/`.
- `preprocess.py` uses cached `headpos/*.csv` and manual `250/1000` event
  scaling instead of Listing 2's inline HPI and `resample(events=events)`, while
  `pnpl`'s `standardize=True` uses channel-wise scaling rather than the paper's
  76,500-feature Welford scaling.

**OMNI.** [../omni/megnist.omni.yaml](../omni/megnist.omni.yaml) defines
clio-core CAE transfers for the 3 serialised `.h5` splits (`iowarp::megnist/serialised`)
and 17 metadata/bad-channel files (`iowarp::megnist/metadata`) directly from
Hugging Face ([source-omni.md](source-omni.md)).
