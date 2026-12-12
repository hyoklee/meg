# Source: the paper (arXiv:2611.21399v1)

- **Origin:** `https://arxiv.org/abs/2611.21399` → [../doc/meg.pdf](../doc/meg.pdf)
  (v1, 16 Nov 2026, cs.LG).
- **Authors:** Teyun Kwon, Pratik Somaiya, Gereon Elvers, Francesco Mantegna,
  Anna Camera, Sven Braeutigam, Mark Woolrich, and Oiwi Parker Jones (PNPL &
  OHBA, University of Oxford).
- **Size:** 17 pages, 8 figures, 5 code listings, 59 references.

## Claims used as checks

| Where | Claim |
|---|---|
| Abstract, §1.3, §2.4 | 12,000 digit trials (0–9, balanced) from 1 right-handed male participant across 3 visits / 4 sessions / 12 runs (1,000 trials/run + 10 catch trials/run) |
| §2.2 | 306-channel MEGIN Triux Neo (102 magnetometers, 204 planar gradiometers), 1,000 Hz, 0.01–330 Hz online bandpass, 5 HPI coils (295, 307, 314, 321, 328 Hz), 2 EOG, 1 ECG; EMG in "session 2, runs 4–6" |
| §2.4 | 750 ms digit presentation + 750 ms fixation cross rest (1,500 ms trial), self-timed halfway break |
| §2.5, Listings 1–3 | MNE-Python 1.4.2 pipeline: HPI headpos, `find_bad_channels_maxwell`, SSS (`destination=(0, 0, 0.04)`), 50/100 Hz notch, 0.1–125 Hz Butterworth bandpass, 250 Hz downsample, epochs `[-50, 950)` ms (250 samples) |
| §2.6–2.7, Listing 4 | Run-level splits: train runs 1–10 (10,000), val run 11 (1,000), test run 12 (1,000); float32 HDF5 with `data`, `labels`, `times`, `sensor_xyz`, `channel_names`, `channel_types` + file attrs |
| §3, Figs. 3–4 | BIDS v1.7.0 directory tree and `derivatives/` tree (`neo/`, `preproc/`, `serialised/`) |
| §4.1–4.2, Fig. 5 | Single-hidden-layer ReLU MLP (76,500 inputs), H ∈ {32..2048} × 10 seeds, AdamW lr=1e-3, bs=32, patience=20; train-fitted standardisation; `H=1024` wins (`26.8 ± 0.8%` val, `22.6 ± 0.8%` test); seed 47 representative (`27.1%` val, `22.6%` test) |
| §4.3, Fig. 6 | 100,000 test-label permutations on seed 47; observed `22.6%`, `p = 1/100001 ≈ 1.0e-5`, α=0.01 critical value `12.3%` (99th pct `12.2%`) |
| §4.4, Figs. 7–8 | Temporal PFI (±50 ms window, 10 repeats) peaks at ~242 ms (`4.8%` drop); planar-gradiometer RMS topographies at 100, 170, 242, 400, 580 ms (Fig. 8 colorbar: `RMS activity (fT/cm)`, `0..6 × 1e-12`) |
| §6–7, Listing 5 | Hosted at `pnpl/MegNIST` on Hugging Face; code at `neural-processing-lab/megnist-paper`; `pnpl.datasets.MegNIST` loader |

The verdict for each claim is in [concept-paper-vs-data.md](concept-paper-vs-data.md).
