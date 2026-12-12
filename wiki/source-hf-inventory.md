# Source: Hugging Face listing (`pnpl/MegNIST`)

- **Origin:** `https://huggingface.co/api/datasets/pnpl/MegNIST/tree/main?recursive=true`.
  Fetched 2026-12-11 by [../src/ref/meg_inventory.py](../src/ref/meg_inventory.py) →
  [../results/inventory.json](../results/inventory.json), summarized in
  [../results/reference_verify.json](../results/reference_verify.json).
- **Size:** **156 files**, **63,403,431,923 bytes** (**63.40 GB** / **59.05 GiB**).
- **Licence:** CC-BY-NC-4.0 (`README.md`, `dataset_description.json`).

## File breakdown by group

| Group | Files | Size (bytes) | Size (GB) | Contents |
|---|---:|---:|---:|---|
| `sub-0/` | 58 | 24,193,476,730 | 24.19 | Raw BIDS `.fif` (13 files due to `ses-1 run-3` split-01/02), `.json`, `_channels.tsv`, `_events.tsv`, `_coordsystem.json`, `_scans.tsv`, plus 1 AppleDouble file |
| `derivatives/preproc/` | 85 | 34,910,960,532 | 34.91 | 12 `headpos/*.csv`, 12 `report/*.html`, 12 `_bad_channels.json`, 12 `_eve.fif`, 13 stage-1 `sss_meg.fif` (incl. `ses-1 run-3` `-1.fif`), 12 stage-2 `ds_meg.fif`, 12 stage-3 `ds_epo.fif` |
| `derivatives/serialised/` | 3 | 3,672,112,686 | 3.67 | `train.h5` (3,060,061,562 B), `val.h5` (306,025,562 B), `test.h5` (306,025,562 B) |
| `derivatives/models/` | 2 | 626,784,130 | 0.63 | `best_model_seed43.pth` (313,392,065 B), `best_model_seed47.pth` (313,392,065 B) |
| `derivatives/neo/` | 3 | 86,212 | <0.01 | `sss_cal.dat` (39,756 B), `ct_sparse.fif` (26,124 B), `sensor_xyz.json` (20,332 B) |
| Root | 5 | 11,633 | <0.01 | `.gitattributes`, `README.md`, `dataset_description.json`, `participants.json`, `participants.tsv` |

## Notables vs Paper Figures 3 & 4

- `derivatives/models/best_model_seed43.pth` and `best_model_seed47.pth` are
  hosted on HF but omitted from Paper Figure 4.
- 12 `*_eve.fif` files exist under `derivatives/preproc/sub-0/ses-*/meg/`
  (omitted from Figure 4), while `*_events.tsv` written there by
  `preprocess.py` is absent.
- `sub-0/ses-3/meg/._sub-0_ses-3_task-MegNIST_run-2_events.tsv` (4,096 B) is
  a macOS AppleDouble file committed inside the BIDS directory.
