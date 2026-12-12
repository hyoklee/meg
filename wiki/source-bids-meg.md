# Source: BIDS MEG recordings (`sub-0/ses-1..4/meg/`)

- **Origin:** `https://huggingface.co/datasets/pnpl/MegNIST/tree/main/sub-0` and
  `derivatives/preproc/`. All 12 runs' sidecars, TSVs, bad-channel JSONs, and
  headpos CSVs verified by [../src/ref/meg_verify.py](../src/ref/meg_verify.py)
  → [../results/reference_verify.json](../results/reference_verify.json).
- **Root metadata:**
  - `dataset_description.json`: `Name: "MegNIST"`, `BIDSVersion: "1.7.0"`,
    `DatasetType: "raw"`, `License: "CC-BY-NC-4.0"`.
  - `participants.tsv`: single row `sub-0` with `age=n/a`, `sex=n/a`,
    `hand=n/a`, `weight=n/a`, `height=n/a`.
  - `coordsystem.json` (per session): `MEGCoordinateSystem: "ElektaNeuromag"`.

## Run-level summary (all 12 runs)

- **Sampling / acquisition:** `1000.0 Hz`, `50.0 Hz` power line, continuous
  recording, 5 HPI coils at `[295.0, 307.0, 314.0, 321.0, 328.0] Hz`.
- **Durations:** `1,530.999 s` (`ses-3 run-3`) to `1,675.999 s` (`ses-1 run-3`).
- **Channels:** 306 MEG (`204 MEGGRADPLANAR` + `102 MEGMAG`), `2 EOG`, `1 ECG`,
  `1 TRIG`, `12 MEGOTHER` = 322 channels in `ses-1, 3, 4`; **323 channels** in
  `ses-2` (`EMGChannelCount = 1`).
- **Events (`*_events.tsv`):** every run has exactly `1,000` digit trials (`100`
  for each of `digit/zero`..`digit/nine`), `10` `button` catch trials, and
  `1,010` `event/rest` markers, plus `event/instructions` (runs 1–2 of each
  session) or `event/thanks` (run 3 of each session).
- **Head position (`derivatives/preproc/headpos/*.csv`):** 1,524 to 1,668 rows
  per run.

See [concept-bids-and-bad-channels.md](concept-bids-and-bad-channels.md) and
[concept-event-timing.md](concept-event-timing.md).
