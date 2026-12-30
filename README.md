# Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load

Elsevier (*Machine Learning with Applications*, `elsarticle`) manuscript repository for physics-informed self-supervised anomaly detection on variable-load synchronous buck-converter frequency-response analysis (FRA) sweeps.

## Submission Files

- [main.tex](main.tex): Main `elsarticle` LaTeX manuscript (9 main figures and 9 main tables; Appendix A adds 1 figure and 5 tables).
- [references.bib](references.bib): Bibliography formatted with `elsarticle-harv.bst` (author–year, as required by the MLWA guide for authors).
- [HIGHLIGHTS.md](HIGHLIGHTS.md): 5 Elsevier highlights (each at most 85 characters).
- [COVER_LETTER.md](COVER_LETTER.md): Submission cover letter for *Machine Learning with Applications*.
- [REVISION_RESPONSE.md](REVISION_RESPONSE.md): Response matrix and verification status for the revision.
- [figures/](figures/): Publication-ready vector PDFs and 300-dpi PNGs, with editable sources in [figures/source/](figures/source/).
- [tables/](tables/): Machine-generated `booktabs` LaTeX tables written from persisted JSON/CSV experiment artifacts.

### Figure inventory

Main text: `fig01_buck_circuit`, `fig02_physics_ssa_fidelity_and_bode`, `fig_method_overview`, `fig_architecture`, `fig03_paired_ratio_audit_and_detectability`, `fig04_pr_curves_and_10seed_ablation`, `fig05_lofo_and_encoder_generalization`, `fig06_noise_frozen_vs_recalibrated`, and `fig07_independent_cohort_and_unseen_loads`.

Appendix A: `fig08_mechanistic_attribution`.

Separate submission asset: `graphical_abstract`. Every figure used by the manuscript has PDF and PNG versions.

### Table inventory

Main text: `table00_datasets`, `table01_converter_parameters`, `table02_variable_load_benchmark`, `table03_10seed_ablation`, `table03b_matched_negatives`, `table07a_independent_cohort`, `table07b_load_holdout`, `table08_operating_points`, and `table09_reserved_calibration`.

Appendix A: `table04_lofo_generalization`, `table05_paired_ratio_audit`, `table06_fra_noise_frozen_vs_recalibrated`, `tableA1_encoder_backbones`, and `tableA2_representation_vs_scorer`.

## Building and Auditing

Compile locally with Tectonic (or Overleaf / TeX Live with `elsarticle` + BibTeX):

```bash
tectonic -X compile main.tex
```

From the sibling code repository (`fault_converters` / `fault-converters-code`), regenerate the derived figures/tables and run the numerical and citation audit:

```bash
MLWA_PAPER_DIR=/absolute/path/to/variable-load-fra-paper uv run python scripts/generate_mlwa_submission_artifacts.py
MLWA_PAPER_DIR=/absolute/path/to/variable-load-fra-paper uv run python scripts/build_mlwa_fig02.py
MLWA_PAPER_DIR=/absolute/path/to/variable-load-fra-paper uv run python scripts/audit_mlwa_submission.py
MLWA_PAPER_DIR=/absolute/path/to/variable-load-fra-paper uv run pytest -p no:cacheprovider tests/evaluation -q
```

## Review and Reproducibility

- [REVIEW.md](REVIEW.md): Cross-repository reproducibility and verification audit for the MLWA submission.
- [DATA_CODE_AVAILABILITY.md](DATA_CODE_AVAILABILITY.md): Code/data repository links, verification vs. full regeneration distinction, and release checklist.
- [fault-converters-code](https://github.com/igmsalinas/fault-converters-code): Object-oriented Python codebase, unit tests, experiment scripts, and derived JSON/CSV numerical summaries.
- [fault-converters-data](https://github.com/igmsalinas/fault-converters-data): Switched Altair PSIM 2026 cohorts (`dataset_02`, `dataset_03_paired_ratio_audit`, `dataset_03_independent`), frozen splits, and multi-seed checkpoints (Git LFS).
