# Contributing

This repository supports the methodological, computational, and formal development of an academic manuscript under preparation for *Behavior Research Methods*.

Development and contributions are currently maintained under the author's direction.

- **Pre-release development:** The repository remains under controlled development. External contributions, public pull requests, and issue submissions are not currently open. These channels may be enabled when the author authorizes public release.

- **Code quality and methodological consistency:** Changes to `src/metrics/` must preserve numerical stability, maintain consistency with the mathematical specifications and formalization in `formalization/mathlib_project/`, and pass the complete automated test suite:

  ```bash
  python -m unittest discover -s tests/unit -v
  ```

- **Simulation reproducibility:** Modifications to simulation procedures must preserve explicit random-seed provenance through `SeedSequence`, maintain the separation between calibration (`N_cal`) and independent validation (`N_val`), and document any changes to the simulation design or generated outputs.

- **Scientific alignment:** Contributions must remain consistent with the methodological scope, assumptions, and documented limitations of the associated manuscript. Changes affecting mathematical definitions, computational behavior, or inferential procedures must be supported by appropriate technical documentation.
