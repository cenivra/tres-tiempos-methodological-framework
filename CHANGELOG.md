# Changelog

All notable preparation steps for this repository are documented here. No public version, tag, or release has been published yet.

## [Unreleased — Pre-publication Preparation]
### Added
- Modularized core trajectory metrics (`src/metrics/metricas_trayectoria.py`), ADEMP synthetic Monte Carlo simulation (`src/simulation/simulacion_ademp.py`), and CSV-driven vector figure generation (`src/visualization/generate_figures.py`).
- Incorporated Lean 4.28.0 formal algebraic proofs (`src/formal_verification/lean_verificacion.lean`) with zero `sorry` or extra axioms.
- Incorporated `diagram-design` v2.6 conceptual diagrams (`figures/methodology/`) and ADEMP vector result figures (`figures/simulation_results/`), plus auxiliary 300 DPI PNG previews (`figures/previews/`).
- Added unit tests (`tests/unit/test_metricas_y_simulacion.py`), environment manifests (`environments/`), and technical documentation (`docs/`).
- Adapted relative paths inside the repository copy (`notebooks/demo_ademp.ipynb`, `tests/unit/test_metricas_y_simulacion.py`, `src/visualization/generate_figures.py`, `src/simulation/simulacion_ademp.py`) without altering any mathematical algorithm or numerical result.
- Added scale-relative tolerances in `src/metrics/metricas_trayectoria.py`, explicit geodesic functionals on $\mathbb{S}^{d-1}$, and unit tests expanding `tests/unit/test_metricas_y_simulacion.py` to 11 tests.
- Added Lean 4.28.0 + Mathlib `v4.28.0` formalization (`formalization/mathlib_project/TresTiempos/{Geometry,Temporal,Inference}.lean`) with 17 verified theorems (including centered probabilistic covariance `cov_diferencia_consecutiva_prob`), portable `lakefile.toml`/`lake-manifest.json`, and `setup_mathlib.ps1`.
- Added closure ADEMP extensions (`src/simulation/simulacion_cierre.py`, `results/scenario_03_cierre/`, `results/scenario_04_cierre/`, `results/resumen_cierre_definitivo.json`) and updated comparative figures (`fig_escenario3_rango_anclajes.pdf`, `fig_escenario4_calibracion_serial.pdf`).
- Added local-only `OSF_PREPRINT_PREPARATION/` documentation for future OSF Preprints and GitHub–Zenodo preservation.
