# Wiki Index

## Overview

- [Overview](overview.md) — MegNIST, what the data and code show, baseline MLP and OMNI in one page
- [Schema](CLAUDE.md) — how this wiki is kept
- [Log](log.md) — what was done, newest first

## Reports (../doc)

- [Key findings](../doc/meg_key_findings.md) — paper vs Hugging Face data and `megnist-paper` code; 8 discrepancies

## Sources

- [Paper](source-paper.md) — arXiv:2611.21399v1 (`doc/meg.pdf`), the claims used as checks
- [Hugging Face listing](source-hf-inventory.md) — `pnpl/MegNIST`: 156 files, 63.40 GB (59.05 GiB)
- [BIDS MEG recordings](source-bids-meg.md) — 4 sessions × 3 runs (`sub-0`), channels, events, headpos, bad channels
- [Serialised HDF5 splits](source-serialised-h5.md) — `train.h5`, `val.h5`, `test.h5` layout, attributes, and `pnpl` loader
- [Paper and PNPL repos](source-paper-repo.md) — `megnist-paper` scripts, notebook, `all_architectures.pkl`, `pfi.npz`, `pnpl`
- [OMNI](source-omni.md) — `omni/megnist.omni.yaml`: 3 serialised `.h5` splits + 17 metadata files → `iowarp::megnist/*`

## Concepts

- [Paper vs data](concept-paper-vs-data.md) — running list of inconsistencies (`I-1`..`I-8`) and reproduced claims
- [BIDS layout and bad channels](concept-bids-and-bad-channels.md) — ses-1 split, ses-2 EMG, ses-4 bad-channel spike, Figure 8 list
- [Event timing](concept-event-timing.md) — 1,000 digit + 10 catch trials per run; trial 0 and post-break timing gap
- [Preprocessing and serialisation](concept-preprocessing-and-serialisation.md) — `preprocess.py` vs Listing 2, Welford vs `pnpl` scaling
- [Baseline MLP](concept-baseline-mlp.md) — 7×10 search (`all_architectures.pkl`), `H=512` vs `H=1024`, seed 47, overfitting gap
- [PFI and topographies](concept-pfi-and-topography.md) — Figure 6 bug, Figure 7 `pfi.npz` split/peak/offset, Figure 8 `T/m` vs `fT/cm`

## Related wikis

- [well](https://github.com/hyoklee/well) — The Well; sibling LLM wiki whose structure this repo follows
- [jerk](https://github.com/hyoklee/jerk) — MM-CleanJerk; the original pattern
