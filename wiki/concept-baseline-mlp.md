# Concept: baseline MLP hyperparameter search

Source: `results/all_architectures.pkl` and `run_hyperparameter_search.py` in
`neural-processing-lab/megnist-paper`, checked by
[../src/ref/meg_verify.py](../src/ref/meg_verify.py) →
[../results/reference_verify.json](../results/reference_verify.json).

## Model and training configuration

- **Architecture:** single-hidden-layer MLP (`76,500 → H → 10`) with ReLU and
  cross-entropy loss, `H ∈ {32, 64, 128, 256, 512, 1024, 2048}`.
- **Optimisation:** AdamW (`lr=1e-3`), batch size `32`, max `200` epochs, early
  stopping on validation accuracy with patience `20`, 10 seeds (`42..51`).
- **Standardisation:** 76,500-feature Welford z-scoring fitted on `train.h5`.

## Results across architectures (`all_architectures.pkl`)

| Hidden size `H` | `n_train` | Train mean (%) | Val mean ± pop SD (%) | Val sample SD (%) | Test mean ± pop SD (%) | Test sample SD (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 32 | 10 | 89.42 | 26.10 ± 0.83 | 0.87 | 21.32 ± 0.92 | 0.97 |
| 64 | 10 | 90.35 | 25.90 ± 0.66 | 0.70 | 21.79 ± 1.59 | 1.68 |
| 128 | 10 | 89.60 | 25.64 ± 0.74 | 0.78 | 21.72 ± 1.56 | 1.64 |
| 256 | 10 | 92.98 | 26.38 ± 0.70 | 0.74 | 22.34 ± 1.02 | 1.07 |
| **512** | 10 | 92.96 | 26.64 ± 0.73 | 0.76 | **22.64 ± 0.78** | **0.82** |
| **1024** | 10 | **93.40** | **26.80 ± 0.74** | **0.78** | 22.57 ± 0.73 | 0.77 |
| 2048 | **2** | 92.96 | 26.39 ± 0.59 | 0.62 | 22.48 ± 1.32 | 1.39 |

## Key observations

- **`H=512` vs `H=1024` (I-1):** Model selection chooses `H=1024` on mean
  validation accuracy (`26.80%` vs `26.64%`, matching paper `26.8 ± 0.8%`).
  However, `H=512` achieves slightly higher mean test accuracy (`22.64%` vs
  `22.57%`) with half as many weights.
- **Incomplete `train_accuracies[2048]` (I-1):** `all_architectures.pkl` stores
  only 2 values (`[88.29, 97.62]`) for `H=2048` training accuracy, whereas
  `val_accuracies` and `test_accuracies` contain all 10 seeds.
- **Representative seed 47 verified:** For `H=1024`, validation accuracies are
  `[25.4, 27.6, 26.8, 26.8, 25.6, 27.1, 27.1, 27.5, 27.6, 26.5]` (median
  `26.95%`). Four seeds tie at `0.15` distance: seeds 44 (`test=22.7%`), 45
  (`23.1%`), 47 (`22.6%`), and 48 (`23.3%`). Test median across all 10 seeds
  is `22.50%`, selecting **seed 47** (`val=27.1%`, `test=22.6%`).
- **Two checkpoints on HF (I-7):** HF `derivatives/models/` hosts both
  `best_model_seed43.pth` (`val=27.6%`, `test=21.2%`) and `best_model_seed47.pth`,
  while `MegNIST_analysis.ipynb` downloads `baseline_model_seed47.pth` from
  GitHub release `v1.0`.
- **Generalisation gap:** `H=1024` averages `93.40%` on train (seed 47:
  `91.59%`), `26.80%` on val (`ses-4 run-2`), and `22.57%` on test (`ses-4
  run-3`) — a ~70.8 pp train-to-test drop and 4.23 pp val-to-test drop.

Related: [source-paper-repo.md](source-paper-repo.md),
[concept-pfi-and-topography.md](concept-pfi-and-topography.md).
