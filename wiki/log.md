# Wiki Log

## [2026-12-11] ingest | Initial MegNIST LLM wiki, verification scripts, and OMNI manifest
- Built `src/ref/meg_inventory.py` and `src/ref/meg_verify.py` and ran them
  against `pnpl/MegNIST` on Hugging Face (156 files, 63.40 GB) and
  `neural-processing-lab/megnist-paper` + `neural-processing-lab/pnpl` on
  GitHub → `results/inventory.json` and `results/reference_verify.json`.
- Generated `omni/make_omni.py` → `omni/megnist.omni.yaml` (3 serialised
  `.h5` splits → `iowarp::megnist/serialised`, 17 metadata/bad-channel JSON/TSV
  files → `iowarp::megnist/metadata`).
- Analyzed `doc/meg.pdf` (arXiv:2611.21399v1) against the HF metadata and
  paper-repo artifacts; wrote `doc/meg_key_findings.md` and populated `wiki/`
  (6 source pages, 6 concept pages, overview, schema, index, and this log).
- Recorded 8 discrepancies (`I-1`..`I-8`), including `H=512` vs `H=1024` test
  accuracy, missing `H=2048` train accuracies in `all_architectures.pkl`,
  `pfi.npz` test-split baseline (`22.6%`) / `4.67%` peak / `-50 ms` offset,
  Figure 8 `T/m` vs `fT/cm` unit mismatch, Figure 6 `threshold_99` `NameError`,
  Session 4 bad-channel spike (5–6 channels), first-trial/post-break
  `0.396–0.544 s` timing gap across all 12 runs, and undocumented HF files +
  macOS `._*` artifact.
