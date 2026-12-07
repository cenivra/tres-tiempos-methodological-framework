# Admissible Metrics and Longitudinal Invariance in Narrative Embedding Trajectories: A Measurement Framework

**Repository:** https://github.com/cenivra/tres-tiempos-methodological-framework  
**Status:** Pre-release development snapshot (unreleased; no formal tag or published DOI assigned yet).  
**Important Scope Notice:** All formal proofs, unit tests, and Monte Carlo simulations in this repository are **mathematical and synthetic**. The framework is **not** clinically validated on human narratives in this repository; empirical validation on human corpora is reserved for a separate subsequent study.

---

## 1. Research Purpose and Relationship to the Manuscript

This repository is the reproducible computational and formal-verification companion to the *Behavior Research Methods* manuscript:

> Gutiérrez Castro, L. *Admissible metrics and longitudinal invariance in narrative embedding trajectories: a measurement framework.*

Longitudinal studies in psychology and computational linguistics increasingly project dated narratives $Y_{pi}$ into vector spaces $\mathbb{R}^d$ (or onto the unit hypersphere $\mathbb{S}^{d-1}$) via contextual language encoders and summarize individual change using Euclidean trajectory functionals: total path length ($L$), net displacement ($D$), tortuosity ($R = L/D$), and mean speed ($\rho_{pi} = \|\Delta Z_{pi}\|_2 / \Delta t^{\mathrm{obs}}_{pi}$).

Drawing on representational measurement theory and structural psychometrics (treating text embeddings as **deterministic composites** rather than reflective indicators), this project formalizes the mathematical and methodological conditions required for valid longitudinal inference over semantic trajectories across **four partially separable dimensions**:

1. **Geometric admissibility under transformation groups ($\mathcal{G}$):** Separating orthogonal ($O(m)$) and similarity ($\mathcal{G}_{\mathrm{sim}} = \{cQ : c > 0, Q \in O(m)\}$) transformations from anisotropic perturbations ($\mathcal{G}_{\mathrm{diag}}, \Lambda Q$ with $\kappa > 1$), replacing unbounded tortuosity $R = L/D$ with scale-normalized bounded straightness $S_{\mathrm{rect}} = D/L \in [0, 1]$, implementing geodesic functionals on $\mathbb{S}^{d-1}$ ($L_{\mathrm{ang}}, D_{\mathrm{ang}}, S_{\mathrm{ang}}$), and clarifying what $\ell_2$ hyperspherical normalization does and does not absorb.
2. **Temporal reparameterization (*gauge*) freedom:** Demonstrating that $\mathrm{d}Z/\mathrm{d}t_{\mathrm{obs}} = v_s \cdot \omega = \widetilde{v}_s \cdot \widetilde{\omega}$ is exactly gauge-invariant under smooth increasing reparameterizations $h \in C^2$, whereas speed ratios $\omega(t_1)/\omega(t_2)$ and acceleration signs $\mathrm{sgn}(\dot{\omega})$ are invariant **only** under the affine subgroup ($h'' \equiv 0$).
3. **Instrumental calibration drift:** Auditing inter-wave stability via contextualized fixed anchors $A_w$, combining relative Frobenius displacement $\|A_w - A_1\|_F / \|A_1\|_F$ (sensitive to inter-wave orthogonal rotations $Q_w$ and translations) with intra-wave pairwise Kendall $\tau_B$ and full-rank anchor coverage ($K_A \ge d$).
4. **Discrete combinatorial limits and serial dependence on $Q_{pi}$:** Characterizing finite-sample combinatorial bounds for intra-individual nonparametric trend tests (Spearman $\rho$ and disjoint-pair Cox–Stuart) over $n_p - 1$ transitions when $n_p \le 12$, exact negative lag-1 serial covariance $-\Sigma_\epsilon$ induced by differencing observational noise, and independent rank-based Monte Carlo $p$-values.

---

## 2. Repository Structure

```text
tres-tiempos-methodological-framework/
├── README.md
├── CITATION.cff
├── CHANGELOG.md
├── LICENSE
├── .gitignore
├── src/
│   ├── metrics/trajectory_metrics.py            # Trajectory metrics, geodesics on S^{d-1}, Q_pi, anchor audit
│   ├── simulation/ademp_simulation.py           # Baseline ADEMP Monte Carlo (N_rep=200, seed=20261203)
│   ├── simulation/closure_simulation.py         # Closure ADEMP extensions (N_cal=5000, N_val=2000, seed=20261206)
│   ├── visualization/generate_figures.py        # Reproducible PDF/PNG figure generator from CSVs
│   └── formal_verification/
│       ├── lean_verification.lean               # Lean 4.28.0 standalone algebraic proofs
│       └── extended_formalization.lean          # Lean 4.28.0 extended standalone proofs
├── formalization/mathlib_project/               # Lean 4.28.0 + Mathlib v4.28.0 formalization
│   ├── TresTiempos/{Geometry,Temporal,Inference}.lean
│   ├── setup_mathlib.ps1                        # Portable Windows MAX_PATH helper
│   └── README.md
├── tests/
│   ├── unit/test_metrics_and_simulation.py      # Automated unittest suite (11 tests)
│   └── formal/run_lean_check.ps1                # Lean 4 + Mathlib verification helper
├── figures/
│   ├── simulation_results/                      # Vector PDF/PNG simulation figures
│   └── previews/                                # 300 DPI PNG previews
├── results/
│   ├── scenario_01..04/                         # Baseline ADEMP CSV outputs
│   ├── scenario_03_closure/                     # K_A=15 vs K_A=20 sensitivity & spectral diagnostics
│   ├── scenario_04_closure/                     # Independent MC calibration under serial dependence
│   ├── ademp_summary.json
│   └── closure_summary.json
├── notebooks/demo_ademp.ipynb                   # Interactive synthetic demonstration notebook
├── environments/
│   ├── requirements.txt
│   └── environment.yml
└── docs/
    ├── mathematical_framework.md
    ├── methodology.md
    ├── simulation_design.md
    ├── reproducibility.md
    ├── formal_verification.md
    ├── data_dictionary.md
    ├── validation_report.md
    ├── figure_manifest.md
    ├── limitations.md
    └── contributing.md
```

---

## 3. Installation and Dependencies

- **Python:** Verified on Python `3.13` (see `environments/requirements.txt` and `environments/environment.yml`).
- **Core packages:** `numpy`, `scipy`, `pandas`, `matplotlib`.
- **Optional formal verification:** Lean `4.28.0` (`elan` toolchain) + Mathlib `v4.28.0`.

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1  |  Linux/macOS: source .venv/bin/activate
pip install -r environments/requirements.txt
```

---

## 4. Execution, Reproducibility, Testing, and Figures

- **Run automated unit tests (11/11):**
  ```bash
  python -m unittest discover -s tests/unit -v
  ```
- **Run Lean 4 formal verification:**
  ```powershell
  .\tests\formal\run_lean_check.ps1
  ```
- **Regenerate baseline ADEMP simulation (`N_rep = 200`, `MASTER_SEED = 20261203`):**
  ```bash
  python src/simulation/ademp_simulation.py
  ```
- **Regenerate closure ADEMP calibration/validation (`N_cal = 5000`, `N_val = 2000`, `MASTER_SEED = 20261206`):**
  ```bash
  python src/simulation/closure_simulation.py
  ```
- **Regenerate vector PDF and 300 DPI PNG figures from verified CSVs:**
  ```bash
  python src/visualization/generate_figures.py
  ```
  See `docs/reproducibility.md` and `docs/data_dictionary.md` for full specifications.

---

## 5. Limitations

- **Synthetic scope:** No real human narratives or pretrained transformer encoders are evaluated in this repository; high-dimensional cone anisotropy ($\mu \neq 0$) and empirical construct validity are outside the synthetic scope.
- **Code-to-manuscript alignment:** Documented in `docs/validation_report.md` and `docs/limitations.md` (Procrustes alignment is formulated strictly as an optional diagnostic in the manuscript and is **not** implemented in `trajectory_metrics.py`).

## 6. Citation and Licensing

- **Citation:** See [`CITATION.cff`](CITATION.cff) (ORCID: `0009-0005-5207-9448`).
- **License:** Licensed under the **MIT License** (see [`LICENSE`](LICENSE)). External Python and Lean 4 / Mathlib (`v4.28.0`) dependencies retain their respective permissive upstream licenses.
