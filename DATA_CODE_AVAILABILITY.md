# Data and code availability

- **Code repository:** [fault-converters-code (`mlwa-v1.0`, commit `fa6d2f9`)](https://github.com/igmsalinas/fault-converters-code/tree/mlwa-v1.0) contains the object-oriented Python framework (`src/`), the bounded SSA physical-manifold residual comparator (`src/evaluation/physical_residual.py`), the frozen-versus-recalibrated noise and holdout evaluation protocols (`src/evaluation/protocols.py`), the matched-pair transfer-ratio audit (`src/evaluation/ratio_audit.py`), the PSIM 2026 cohort designer (`src/data/cohort_designer.py`), the unit test suite (`tests/`), experiment scripts (`scripts/`), and derived JSON/CSV publication summaries (`papers/results/mlwa_study_dataset02/`).
- **Data repository:** [fault-converters-data (`mlwa-v1.0`, commit `f0d43ba`)](https://github.com/igmsalinas/fault-converters-data/tree/mlwa-v1.0) contains the switched Altair PSIM 2026 sweeps, manifests, frozen splits, archived fixed-load evaluation records, and trained multi-seed checkpoints (including `experiments/dataset_02_mlwa_study/load_holdout/`, using Git LFS for large binary files), including `dataset_02` (800 sweeps), `dataset_03_paired_ratio_audit` (147 matched healthy--fault sweeps), and `dataset_03_independent` (280 independent sweeps).

## Verification vs. Full Regeneration

To maintain transparent reproducibility claims, we distinguish two levels of reproduction:

1. **Verification and artifact replay (CPU or GPU, no PSIM license required):** All manuscript tables, figures, paired sign-flip tests, bounded SSA physical-manifold residual benchmarks, frozen-versus-recalibrated noise sweeps, paired ratio discrepancy audits, and independent-cohort evaluations can be verified directly by replaying the archived checkpoints, frozen splits, preprocessors, and raw PSIM `.txt` sweeps using `uv` / `pytest` and the audit scripts in `scripts/`.
2. **Full regeneration from scratch:** Regenerating raw switched AC sweeps from `buck.psimsch` requires Altair PSIM 2026 with `psimapipy` on Windows (`data/generate_data.py` and `data/generate_mlwa_cohorts.py`). Retraining all multi-seed neural models (`dataset_02` ablations, 5-architecture comparison, LOFO, and unseen-load holdouts) requires a CUDA-capable GPU; minor floating-point variations across cuDNN/XLA versions are expected relative to the archived checkpoints (replaying archived checkpoints reproduces mean F1 within $10^{-3}$).

## Tagged Release Checklist Before Final Submission

Local commits and annotated tags `mlwa-v1.0` are prepared at:
- `fault-converters-code`: `fa6d2f916572d2f5ba910170da3a7a0c1ea035a6` (`mlwa-v1.0`)
- `fault-converters-data`: `f0d43ba8b4f2587887fdad423aed4a132a28d731` (`mlwa-v1.0`)

Before locking the camera-ready URLs/DOIs:
1. Push the commits and `mlwa-v1.0` tags (including Git LFS objects) to GitHub for `fault-converters-code`, `fault-converters-data`, and `variable-load-fra-paper`, and optionally mint Zenodo DOIs.
2. Verify clean checkout + selective Git LFS download permissions on the pushed `mlwa-v1.0` tags.
