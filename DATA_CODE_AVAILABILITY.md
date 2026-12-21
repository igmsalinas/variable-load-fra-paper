# Data and code availability

- **Code repository:** [fault-converters-code (`mlwa-v1.2`, commit `9e3871e`)](https://github.com/igmsalinas/fault-converters-code/tree/mlwa-v1.2) contains the object-oriented Python framework (`src/`), the bounded SSA physical-manifold residual comparator (`src/evaluation/physical_residual.py`), the frozen-versus-recalibrated noise and holdout evaluation protocols (`src/evaluation/protocols.py`), the matched-pair transfer-ratio audit (`src/evaluation/ratio_audit.py`), the PSIM 2026 cohort designer (`src/data/cohort_designer.py`), the unit test suite (`tests/`), experiment scripts (`scripts/`), and derived JSON/CSV publication summaries (`papers/results/mlwa_study_dataset02/`).
- **Data repository:** [fault-converters-data (`mlwa-v1.0`, commit `5daf3ab`)](https://github.com/igmsalinas/fault-converters-data/releases/tag/mlwa-v1.0) contains the switched Altair PSIM 2026 sweeps (`dataset_02` 800 sweeps, `dataset_03_paired_ratio_audit` 147 matched healthy--fault sweeps, and `dataset_03_independent` 280 independent sweeps), manifests, frozen splits, archived fixed-load evaluation records, and trained multi-seed checkpoints (historical binaries via Git LFS; unseen-load holdout `best`/`final` checkpoints attached directly as `load_holdout_checkpoints.tar.gz`, SHA-256 `58f1621134e7a2b325f73c6ba26e2ba6f4ae8f2a46d32aaca00dd1ef2d03fe32`, on the `mlwa-v1.0` GitHub Release).

## Verification vs. Full Regeneration

To maintain transparent reproducibility claims, we distinguish two levels of reproduction:

1. **Verification and artifact replay (CPU or GPU, no PSIM license required):** All manuscript tables, figures, paired sign-flip tests, bounded SSA physical-manifold residual benchmarks, frozen-versus-recalibrated noise sweeps, paired ratio discrepancy audits, and independent-cohort evaluations can be verified directly by replaying the archived checkpoints, frozen splits, preprocessors, and raw PSIM `.txt` sweeps using `uv` / `pytest` and the audit scripts in `scripts/`.
2. **Full regeneration from scratch:** Regenerating raw switched AC sweeps from `buck.psimsch` requires Altair PSIM 2026 with `psimapipy` on Windows (`data/generate_data.py` and `data/generate_mlwa_cohorts.py`). Retraining all multi-seed neural models (`dataset_02` ablations, 5-architecture comparison, LOFO, and unseen-load holdouts) requires a CUDA-capable GPU; minor floating-point variations across cuDNN/XLA versions are expected relative to the archived checkpoints (replaying archived checkpoints reproduces mean F1 within $10^{-3}$).

## Published Release Snapshot

Published GitHub commits and annotated tags:
- `fault-converters-code`: `9e3871eb9cb226b5f1f7e20e2e8df3ad870e09fb` (`mlwa-v1.2`, revision 1 with the load-only ratio audit and regenerated tables and figures; `mlwa-v1.1` = `f89a149` and `mlwa-v1.0` = `fa6d2f9` hold the submitted version)
- `fault-converters-data`: `5daf3ab7c44fe8fc69af50b599b8396458f7764e` (`mlwa-v1.0`, GitHub Release with `load_holdout_checkpoints.tar.gz`)
