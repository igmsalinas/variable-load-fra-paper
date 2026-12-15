# Physics-Informed Negative Sampling for Anomaly Detection in Buck-Converter Frequency Responses under Variable Load

Elsevier (*Machine Learning with Applications*, `elsarticle`) manuscript repository for physics-informed self-supervised anomaly detection on variable-load synchronous buck-converter frequency-response analysis (FRA) sweeps.

## Submission Files

- [main.tex](main.tex): Main `elsarticle` LaTeX manuscript (8 main figures, 7 main tables, 2 appendix tables, ~6,000 prose words).
- [references.bib](references.bib): Bibliography formatted with `elsarticle-num.bst` (35 cited entries).
- [HIGHLIGHTS.md](HIGHLIGHTS.md): 5 Elsevier highlights (each strictly $\le 85$ characters).
- [COVER_LETTER.md](COVER_LETTER.md): Submission cover letter for *Machine Learning with Applications*.
- [figures/](figures/): Publication-ready vector PDFs and 300-dpi PNGs (`fig01`–`fig08` plus `graphical_abstract.{pdf,png}`), along with editable vector sources in [figures/source/](figures/source/).
- [tables/](tables/): Machine-generated `booktabs` LaTeX tables (`table01`–`table07`, `tableA1`–`tableA2`) written directly from persisted JSON/CSV experiment artifacts.

## Building and Auditing

Compile locally with Tectonic (or Overleaf / TeX Live with `elsarticle` + BibTeX):

```bash
tectonic -X compile main.tex
```

From the sibling code repository (`fault_converters` / `fault-converters-code`), regenerate all derived figures/tables and verify 100% numerical and citation consistency:

```bash
.venv/bin/python scripts/generate_mlwa_submission_artifacts.py
.venv/bin/python scripts/audit_mlwa_submission.py
.venv/bin/pytest tests/evaluation/test_mlwa_submission_audit.py
```

## Review and Reproducibility

- [REVIEW.md](REVIEW.md): Cross-repository reproducibility and verification audit for the MLWA submission.
- [DATA_CODE_AVAILABILITY.md](DATA_CODE_AVAILABILITY.md): Code/data repository links, verification vs. full regeneration distinction, and release checklist.
- [fault-converters-code](https://github.com/igmsalinas/fault-converters-code): Object-oriented Python codebase, unit tests, experiment scripts, and derived JSON/CSV numerical summaries.
- [fault-converters-data](https://github.com/igmsalinas/fault-converters-data): Switched Altair PSIM 2026 cohorts (`dataset_02`, `dataset_03_paired_ratio_audit`, `dataset_03_independent`), frozen splits, and multi-seed checkpoints (Git LFS).
