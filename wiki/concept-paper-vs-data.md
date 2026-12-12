# Concept: paper vs data and code (running list)

The full report is [../doc/meg_key_findings.md](../doc/meg_key_findings.md).
Each ID below is a finding verified against `pnpl/MegNIST` on Hugging Face and
`neural-processing-lab/megnist-paper` + `pnpl` on GitHub via
[../src/ref/meg_verify.py](../src/ref/meg_verify.py) →
[../results/reference_verify.json](../results/reference_verify.json).

| ID | Paper | Data / Code | Page |
|---|---|---|---|
| I-1 | `H=1024` best (`22.6 ± 0.8%` test); 7×10 grid | `H=512` (`22.64%`) edges out `H=1024` (`22.57%`) on mean test accuracy; `train_accuracies[2048]` in `all_architectures.pkl` has 2 entries instead of 10 | [concept-baseline-mlp.md](concept-baseline-mlp.md) |
| I-2 | §4.4 / Fig. 7 PFI peaks at `242 ms` (`4.8%` drop); split unspecified | `results/pfi.npz` has `baseline_acc = 22.6%` (test), `peak_importance = 4.67%`, `peak_time_ms = 292 ms` shifted `-50 ms` by notebook; notebook reruns on `val.h5` | [concept-pfi-and-topography.md](concept-pfi-and-topography.md) |
| I-3 | Fig. 8 colorbar `RMS activity (fT/cm)` (`0..6 × 1e-12`) | Notebook notes MNE values are `T/m` (`6e-12 T/m = 60 fT/cm`) and hardcodes extra `MEG1411` in `BAD_CHANNELS` | [concept-pfi-and-topography.md](concept-pfi-and-topography.md) |
| I-4 | Fig. 6 100k permutation test | `MegNIST_analysis.ipynb` Cell 17 defines `percentile_99` then references undefined `threshold_99` (`NameError`), and saves `_seed42.npz` from `rng(47)` | [concept-pfi-and-topography.md](concept-pfi-and-topography.md) |
| I-5 | Bad channels identified and SSS-interpolated per run | Sessions 1–3 have 1–4 bad channels; Session 4 (`val`/`test`) jumps to 5–6 (`MEG0911–0923`, two full triplets) | [concept-bids-and-bad-channels.md](concept-bids-and-bad-channels.md) |
| I-6 | 750 ms digit + 750 ms rest per trial | In all 12 `events.tsv` files, trial `0` and post-break trial `505` have `0.396–0.544 s` stimulus-to-rest gaps | [concept-event-timing.md](concept-event-timing.md) |
| I-7 | Figs. 3–4 BIDS + derivatives layout; §2.1 right-handed male | HF ships undocumented `best_model_seed43.pth`/`seed47.pth`, 12 `*_eve.fif`, and macOS `._*` in `ses-3`; `participants.tsv` is all `n/a`; EMG "runs 4–6" = `ses-2` `run-1..3` | [concept-bids-and-bad-channels.md](concept-bids-and-bad-channels.md) |
| I-8 | Listing 2 inline HPI + `resample(events=events)`; Listing 5 `pnpl` loader | `preprocess.py` loads cached `headpos/*.csv` and scales events manually; `pnpl` `standardize=True` is channel-wise (clipped `±10`) vs paper's 76,500-feature Welford scaling | [concept-preprocessing-and-serialisation.md](concept-preprocessing-and-serialisation.md) |

Reproduced: 4 sessions × 3 runs (12,000 digit trials + 120 catch trials, 100 per
digit per run), 306 MEG channels at 1,000 Hz raw / 250 Hz downsampled, ses-1
run-3 split files, float32 `.h5` sizes, `H=1024` validation win (`26.80%`), and
seed 47 (`27.1%` val, `22.6%` test) selection.
