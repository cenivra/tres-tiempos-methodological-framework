# Contributing

This repository accompanies an academic methodological manuscript under preparation for *Behavior Research Methods*.

- **Pre-release status:** Public pull requests and external issues are not active until the author authorizes public release.
- **Code & test standards:** All changes to `src/metrics/` must preserve scale-relative numerical stability, pass `python -m unittest discover -s tests/unit -v`, and remain consistent with the formal specifications in `formalization/mathlib_project/` and the manuscript.
- **Reproducibility:** Any simulation changes must preserve explicit `SeedSequence` provenance and strict separation between null calibration ($N_{\mathrm{cal}}$) and independent validation ($N_{\mathrm{val}}$).
