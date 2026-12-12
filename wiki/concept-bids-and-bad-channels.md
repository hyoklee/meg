# Concept: BIDS layout and bad channels

Source: [../results/reference_verify.json](../results/reference_verify.json)
(from [../src/ref/meg_verify.py](../src/ref/meg_verify.py)) and
[../results/inventory.json](../results/inventory.json).

## Acquisition layout across sessions

| Session | Runs | Split role | Recording duration (s) | EMG | Bad channels (`*_bad_channels.json`) |
|---|---|---|---|---|---|
| `ses-1` | `run-1, 2, 3` | Train (runs 1–3) | 1552.0, 1546.0, 1676.0 | 0 | 2, 2, 2 (`MEG1412, MEG1413`) |
| `ses-2` | `run-1, 2, 3` | Train (runs 4–6) | 1566.0, 1545.0, 1539.0 | **1** | 1, 1, 3 (`MEG1443`; run-3 adds `MEG0921, MEG0922`) |
| `ses-3` | `run-1, 2, 3` | Train (runs 7–9) | 1548.0, 1533.0, 1531.0 | 0 | 3, 2, 4 (`MEG1443, MEG0922` ± `MEG2211, MEG0821, MEG2011`) |
| `ses-4` | `run-1` | Train (run 10) | 1587.0 | 0 | **5** (`MEG0911, MEG0912, MEG0921, MEG0922, MEG0923`) |
| `ses-4` | `run-2` | **Validation** (run 11) | 1543.0 | 0 | **6** (`MEG0911, MEG0912, MEG0913, MEG0921, MEG0922, MEG0923`) |
| `ses-4` | `run-3` | **Test** (run 12) | 1539.0 | 0 | **6** (`MEG0911, MEG0912, MEG0913, MEG0921, MEG0922, MEG0923`) |

## Observations

- **Session 4 bad-channel spike (I-5):** In validation and test (`ses-4` runs
  2–3), two full Elekta Neuromag sensor triplets (`MEG091x` and `MEG092x`)
  were flagged noisy and interpolated via Maxwell SSS, compared with 1–4 noisy
  channels in earlier sessions. No flat channels occur in any run.
- **Figure 8 `BAD_CHANNELS` mismatch (I-3):** `MegNIST_analysis.ipynb` Cell 22
  sets `BAD_CHANNELS` to those 6 channels plus `MEG1411`, which is not listed
  in `ses-4 run-3`'s `bad_channels.json` (and is already interpolated in
  `test.h5`).
- **Session 2 EMG naming (I-7):** Paper §2.2 states EMG was recorded in
  "(session 2, runs 4–6)". In BIDS, `ses-2` uses `run-1`, `run-2`, `run-3`
  (global runs 4–6 of 12). Confirmed: `EMGChannelCount = 1` (323 channels) in
  `ses-2` only.
- **Raw split & BIDS hygiene (I-7):** `ses-1 run-3` raw data is split across
  `split-01_meg.fif` (2.15 GB) and `split-02_meg.fif` (25.6 MB), producing a
  continuation file `*_proc-bads+headpos+sss_meg-1.fif` (85.7 MB) in Stage 1.
  `sub-0/ses-3/meg/` also contains a stray 4,096 B macOS AppleDouble file
  `._sub-0_ses-3_task-MegNIST_run-2_events.tsv`.
- **`participants.tsv`:** All demographic fields (`age, sex, hand, weight,
  height`) are `n/a` for anonymisation, unlike §2.1's prose ("right-handed male
  volunteer").

Related: [source-bids-meg.md](source-bids-meg.md),
[source-hf-inventory.md](source-hf-inventory.md).
