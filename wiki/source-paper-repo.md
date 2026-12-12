# Source: `megnist-paper` and `pnpl` GitHub repositories

- **Paper repository:** `https://github.com/neural-processing-lab/megnist-paper`
  (MIT License).
  - `preprocess.py` — 10-step MNE preprocessing pipeline (`bads+headpos+sss+notch+bp+ds`).
  - `serialise.py` — converts epoched `.fif` files into `train.h5`, `val.h5`, `test.h5`.
  - `run_hyperparameter_search.py` — full 7-architecture (`32..2048`) × 10-seed (`42..51`) MLP search + representative checkpoint retraining.
  - `MegNIST_analysis.ipynb` — 26-cell Colab notebook reproducing Figures 5–8 from released artifacts (`baseline_model_seed47.pth` from GitHub `v1.0` release, `results/all_architectures.pkl`, `results/pfi.npz`).
  - `results/all_architectures.pkl` and `results/pfi.npz` — inspected by
    [../src/ref/meg_verify.py](../src/ref/meg_verify.py) →
    [../results/reference_verify.json](../results/reference_verify.json).
- **PNPL toolkit:** `https://github.com/neural-processing-lab/pnpl`
  - `pnpl/datasets/megnist/dataset.py` (`MegNIST`) — PyTorch `Dataset` wrapping `EpochedH5Mixin`, `HFDownloadMixin`, `StandardizationMixin`, `DigitClassification`.
  - `pnpl/tasks/megnist/digit_classification.py` (`DigitClassification`) — 10-class `zero..nine` task.
  - `docs/megnist.md` — documents `standardize=False` default and warns about channel-wise vs feature-wise scaling.

See [concept-baseline-mlp.md](concept-baseline-mlp.md),
[concept-pfi-and-topography.md](concept-pfi-and-topography.md), and
[concept-preprocessing-and-serialisation.md](concept-preprocessing-and-serialisation.md).
