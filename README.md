# Admissible Metrics and Longitudinal Invariance in Narrative Embedding Trajectories: A Measurement Framework

![Scientific visualization of longitudinal semantic trajectories, geometric transformations, and measurement invariance](figures/readme-cover.jpg)

<p align="center">
  <strong>A mathematical, computational, and formally verified framework for measuring change in longitudinal narrative embeddings.</strong>
</p>

<p align="center">
  <a href="https://github.com/cenivra/tres-tiempos-methodological-framework">
    <img src="https://img.shields.io/badge/repository-GitHub-181717?logo=github" alt="GitHub repository">
  </a>
  <img src="https://img.shields.io/badge/status-pre--release-orange" alt="Pre-release">
  <img src="https://img.shields.io/badge/Python-3.13-blue?logo=python" alt="Python 3.13">
  <img src="https://img.shields.io/badge/Lean-4.28.0-5E5E5E" alt="Lean 4.28.0">
  <img src="https://img.shields.io/badge/Mathlib-v4.28.0-5E5E5E" alt="Mathlib v4.28.0">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
</p>

<p align="center">
  <a href="https://orcid.org/0009-0005-5207-9448">ORCID: 0009-0005-5207-9448</a>
</p>

---

## Repository status and scope

**Repository:** [cenivra/tres-tiempos-methodological-framework](https://github.com/cenivra/tres-tiempos-methodological-framework)

**Development status:** Pre-release development snapshot. No formal release tag or published DOI has been assigned.

**Associated manuscript:**

Gutiérrez Castro, L. *Admissible metrics and longitudinal invariance in narrative embedding trajectories: a measurement framework.*

This repository is the computational, simulation, and formal-verification companion to a methodological manuscript prepared for *Behavior Research Methods*.

> **Important scope notice**
>
> The formal proofs, automated tests, and Monte Carlo simulations included in this repository concern mathematical properties, computational procedures, and synthetic data-generating scenarios. This repository does not constitute clinical validation or empirical validation of the framework on human narratives. Evaluation using human narrative corpora belongs to a separate subsequent empirical study.

The repository is designed to make the mathematical assumptions, computational procedures, simulation designs, and formalized results inspectable and reproducible.

---

## 1. Research purpose

Longitudinal studies in psychology and computational linguistics increasingly represent dated narratives as vectors in an embedding space.

Let \(Y_{pi}\) denote the narrative produced by participant \(p\) at observation \(i\). A contextual language encoder maps each narrative into a representation:

\[
Z_{pi}=f(Y_{pi})\in\mathbb{R}^{d}.
\]

When normalized, the representation may also be considered on the unit hypersphere:

\[
Z_{pi}\in\mathbb{S}^{d-1}.
\]

Longitudinal change is frequently summarized using Euclidean trajectory functionals, including:

- Total path length \((L)\).
- Net displacement \((D)\).
- Tortuosity \((R=L/D)\).
- Mean transition speed:

\[
\rho_{pi}
=
\frac{
\lVert Z_{p,i+1}-Z_{pi}\rVert_2
}{
\Delta t^{\mathrm{obs}}_{pi}
}.
\]

However, these quantities are not automatically comparable across measurement occasions. Their interpretation depends on the geometry of the embedding space, temporal parameterization, calibration stability, and the finite-sample structure of individual trajectories.

Drawing on representational measurement theory and structural psychometrics, this framework treats text embeddings as **deterministic representational composites rather than reflective measurement indicators**.

Its purpose is to formalize the mathematical and methodological conditions under which longitudinal inferences about semantic trajectories can be interpreted.

The framework addresses four partially separable dimensions.

### 1.1 Geometric admissibility under transformation groups

The framework distinguishes transformations that preserve relevant geometric properties from those that introduce distortions.

It considers:

- Orthogonal transformations:

\[
Q\in O(d).
\]

- Similarity transformations:

\[
\mathcal{G}_{\mathrm{sim}}
=
\left\{cQ:c>0,\ Q\in O(d)\right\}.
\]

- Anisotropic transformations, represented through non-uniform scaling and coordinate transformations, such as:

\[
\Lambda Q,
\qquad
\kappa(\Lambda)>1.
\]

The framework examines how these transformations affect trajectory functionals and distinguishes changes in coordinate representation from changes in geometric structure.

A central methodological adjustment is the use of bounded, scale-normalized straightness:

\[
S_{\mathrm{rect}}
=
\frac{D}{L}
\in[0,1],
\]

for non-degenerate trajectories with \(L>0\).

This complements the conventional tortuosity measure:

\[
R=\frac{L}{D},
\]

which is undefined when \(D=0\) and unbounded as displacement approaches zero.

The stationary trajectory case \((L=0)\) must be treated separately rather than evaluated through the undefined ratio \(0/0\).

For normalized embeddings, the framework also considers geodesic functionals on the unit hypersphere:

- Angular path length \((L_{\mathrm{ang}})\).
- Angular net displacement \((D_{\mathrm{ang}})\).
- Angular straightness \((S_{\mathrm{ang}})\).

It further clarifies the geometric implications and limitations of \(\ell_2\) hyperspherical normalization, particularly its inability to remove arbitrary anisotropic distortions.

### 1.2 Temporal reparameterization and gauge freedom

Observed time and latent temporal progression need not represent the same parameterization.

The framework analyzes the relationship:

\[
\frac{\mathrm{d}Z}{\mathrm{d}t_{\mathrm{obs}}}
=
v_s\cdot\omega
=
\widetilde{v}_s\cdot\widetilde{\omega}.
\]

Under smooth increasing temporal reparameterizations \(h\in C^2\), this product is exactly invariant when the latent speed and temporal scaling are transformed consistently.

However, not all derived temporal quantities retain this invariance.

The framework distinguishes:

- Quantities invariant under general smooth increasing reparameterizations.
- Speed ratios such as \(\omega(t_1)/\omega(t_2)\).
- Acceleration-related quantities such as \(\operatorname{sgn}(\dot{\omega})\), whose invariance is restricted to the affine subgroup under the specified formulation.

This distinction is essential when interpreting apparent changes in trajectory speed or acceleration across observation intervals.

### 1.3 Instrumental calibration drift

Longitudinal comparisons require an assessment of whether the representational instrument remains sufficiently stable across measurement waves.

The framework considers contextualized fixed anchors \(A_w\) and combines complementary diagnostics.

**Relative Frobenius displacement:**

\[
\delta_A(w)
=
\frac{
\lVert A_w-A_1\rVert_F
}{
\lVert A_1\rVert_F
}.
\]

This diagnostic evaluates displacement between anchor representations and is sensitive to changes such as inter-wave rotations and translations under the specified representation.

**Intra-wave pairwise rank stability:**

Kendall's \(\tau_B\) is used to examine the preservation of pairwise relationships among anchors within each wave.

**Anchor coverage:**

The framework considers the full-rank coverage condition:

\[
K_A\geq d,
\]

where \(K_A\) represents the number of available anchors and \(d\) the embedding dimension.

These diagnostics address complementary aspects of calibration stability; no single index is assumed to establish complete measurement invariance.

### 1.4 Discrete combinatorial limits and serial dependence

Individual longitudinal trajectories often contain relatively few observations.

For a participant with \(n_p\) observations, the number of available transitions is:

\[
n_p-1.
\]

The framework characterizes finite-sample combinatorial limitations for nonparametric within-person trend procedures, particularly:

- Spearman rank correlation.
- Disjoint-pair Cox–Stuart testing.

The analysis explicitly considers short trajectories, particularly those with:

\[
n_p\leq12.
\]

It also examines the negative lag-1 covariance induced by differencing observational errors.

Under independent, identically distributed observational errors with covariance matrix \(\Sigma_{\epsilon}\):

\[
\operatorname{Cov}
\left(
\Delta\epsilon_i,
\Delta\epsilon_{i+1}
\right)
=
-\Sigma_{\epsilon}.
\]

This dependence structure is important because successive differences are not statistically independent, even when the original observational errors are independent.

Independent rank-based Monte Carlo calibration is used to investigate the behavior of the relevant inferential procedures under the specified synthetic scenarios.

---

## 2. Repository architecture

The repository separates mathematical definitions, simulation procedures, formal verification, automated tests, reproducible outputs, and methodological documentation.

```text
tres-tiempos-methodological-framework/
│
├── README.md
├── CITATION.cff
├── CHANGELOG.md
├── LICENSE
├── .gitignore
│
├── assets/
│   └── readme-cover.png
│
├── src/
│   ├── metrics/
│   │   └── trajectory_metrics.py
│   │
│   ├── simulation/
│   │   ├── ademp_simulation.py
│   │   └── closure_simulation.py
│   │
│   ├── visualization/
│   │   └── generate_figures.py
│   │
│   └── formal_verification/
│       ├── lean_verification.lean
│       └── extended_formalization.lean
│
├── formalization/
│   └── mathlib_project/
│       ├── TresTiempos/
│       │   ├── Geometry.lean
│       │   ├── Temporal.lean
│       │   └── Inference.lean
│       ├── setup_mathlib.ps1
│       └── README.md
│
├── tests/
│   ├── unit/
│   │   └── test_metrics_and_simulation.py
│   │
│   └── formal/
│       └── run_lean_check.ps1
│
├── figures/
│   ├── simulation_results/
│   └── previews/
│
├── results/
│   ├── scenario_01/
│   ├── scenario_02/
│   ├── scenario_03/
│   ├── scenario_04/
│   ├── scenario_03_closure/
│   ├── scenario_04_closure/
│   ├── ademp_summary.json
│   └── closure_summary.json
│
├── notebooks/
│   └── demo_ademp.ipynb
│
├── environments/
│   ├── requirements.txt
│   └── environment.yml
│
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

The structure above describes the intended repository layout, including the README cover asset. File and directory names should remain synchronized with the actual repository.

### Main components

| Component | Purpose |
|---|---|
| `src/metrics/` | Trajectory metrics, hyperspherical geodesics, \(Q_{pi}\), and anchor diagnostics. |
| `src/simulation/` | Baseline and closure-oriented ADEMP Monte Carlo experiments. |
| `src/visualization/` | Reproducible generation of figures from simulation outputs. |
| `src/formal_verification/` | Standalone Lean algebraic proofs. |
| `formalization/mathlib_project/` | Extended Lean 4 and Mathlib formalization. |
| `tests/` | Automated computational tests and formal-verification procedures. |
| `results/` | CSV outputs, scenario summaries, and simulation diagnostics. |
| `figures/` | Generated vector figures and high-resolution previews. |
| `docs/` | Mathematical, methodological, computational, and reproducibility specifications. |

---

## 3. Installation and dependencies

### Python environment

The computational implementation is configured for Python 3.13.

Core dependencies include:

- NumPy
- SciPy
- pandas
- Matplotlib

Create and activate a virtual environment from the repository root.

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip
python -m pip install -r environments/requirements.txt
```

**Linux/macOS:**

```bash
python -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r environments/requirements.txt
```

Alternatively, the Conda environment specification is available at:

```text
environments/environment.yml
```

### Lean 4 and Mathlib

Formal verification requires:

- Lean 4.28.0.
- Elan, the Lean toolchain manager.
- Mathlib v4.28.0.

The extended formalization is located in:

```text
formalization/mathlib_project/
```

The Lean toolchain and dependency configuration should be taken from the project files. Avoid manually changing the Lean or Mathlib versions when reproducing the formal verification.

---

## 4. Execution and reproducibility

The following commands reproduce the principal computational procedures.

### 4.1 Automated Python tests

Run the unit-test suite from the repository root:

```bash
python -m unittest discover -s tests/unit -v
```

The current test module contains 11 automated tests covering the implemented metrics and simulation procedures.

### 4.2 Lean 4 standalone formal verification

From the repository root, run:

```powershell
.\tests\formal\run_lean_check.ps1
```

This helper executes the standalone Lean verification procedure.

### 4.3 Build the extended Mathlib formalization

The extended Lean project must be compiled from its own project directory.

```powershell
Set-Location formalization/mathlib_project
lake build
```

Equivalent command in Bash:

```bash
cd formalization/mathlib_project
lake build
```

The build checks the modules configured in the Mathlib project, including:

```text
TresTiempos/Geometry.lean
TresTiempos/Temporal.lean
TresTiempos/Inference.lean
```

The standalone verification helper and the Mathlib project build are distinct procedures and should be reported separately.

### 4.4 Baseline ADEMP Monte Carlo simulation

The baseline simulation uses:

\[
N_{\mathrm{rep}}=200
\]

with:

\[
\mathrm{MASTER\_SEED}=20261203.
\]

Execute:

```bash
python src/simulation/ademp_simulation.py
```

### 4.5 Closure ADEMP calibration and validation

The closure simulation uses:

\[
N_{\mathrm{cal}}=5000,
\qquad
N_{\mathrm{val}}=2000
\]

with:

\[
\mathrm{MASTER\_SEED}=20261206.
\]

Execute:

```bash
python src/simulation/closure_simulation.py
```

These procedures generate the corresponding scenario outputs and summary files.

### 4.6 Figure generation

After the required simulation CSV files are available, regenerate the figures using:

```bash
python src/visualization/generate_figures.py
```

The generator produces vector PDF figures and high-resolution PNG previews.

The corresponding output locations are:

```text
figures/simulation_results/
figures/previews/
```

For detailed specifications, see:

- `docs/reproducibility.md`
- `docs/simulation_design.md`
- `docs/data_dictionary.md`
- `docs/figure_manifest.md`

---

## 5. Formalization and verification strategy

The repository includes two complementary levels of formalization.

**Standalone Lean verification**

The files:

```text
src/formal_verification/lean_verification.lean
src/formal_verification/extended_formalization.lean
```

contain standalone algebraic formalizations and proofs.

**Lean 4 + Mathlib project**

The extended project is organized into three mathematical modules:

| Module | Formalization domain |
|---|---|
| `Geometry.lean` | Geometric properties and trajectory-related structures. |
| `Temporal.lean` | Temporal transformations and invariance properties. |
| `Inference.lean` | Inferential and combinatorial properties. |

The exact scope of verified propositions is defined by the Lean source files themselves.

A successful compilation establishes that the included Lean declarations and proofs are accepted by the configured Lean environment. It does not, by itself, establish the empirical validity of the broader methodological framework or prove claims that have not been formalized in the source code.

Additional details are documented in:

```text
docs/formal_verification.md
```

---

## 6. Limitations and interpretation

The present repository has a deliberately restricted scope.

### 6.1 Synthetic and mathematical scope

No real human narrative corpus or pretrained transformer encoder is evaluated in the current computational experiments.

The Monte Carlo simulations investigate behavior under explicitly specified synthetic data-generating mechanisms. Their results should not be interpreted as evidence of clinical performance, construct validity, or empirical generalizability.

### 6.2 High-dimensional embedding structure

High-dimensional cone anisotropy \((\mu\neq0)\) and empirical construct validity remain outside the current synthetic scope.

The behavior of the proposed diagnostics under real encoder representations requires a separate empirical investigation.

### 6.3 Code-to-manuscript alignment

The relationship between the computational implementation and the methodological manuscript is documented in:

```text
docs/validation_report.md
docs/limitations.md
```

In particular, Procrustes alignment is formulated as an optional diagnostic in the manuscript. It is not implemented in `trajectory_metrics.py`.

This distinction is maintained to avoid attributing computational capabilities to the repository that are not present in the current implementation.

### 6.4 Interpretation of results

The repository should be interpreted as a methodological and computational development resource.

Its formal proofs, tests, and simulations support the examination of specific mathematical properties and implementation procedures. They do not replace empirical measurement studies or independent evaluation using human narrative data.

---

## 7. Documentation

The `docs/` directory contains the extended specifications:

| Document | Description |
|---|---|
| `mathematical_framework.md` | Mathematical definitions, assumptions, and geometric framework. |
| `methodology.md` | Methodological rationale and measurement considerations. |
| `simulation_design.md` | ADEMP simulation design and synthetic scenarios. |
| `reproducibility.md` | Computational environment and reproduction instructions. |
| `formal_verification.md` | Lean verification structure and proof documentation. |
| `data_dictionary.md` | Description of simulation outputs and variables. |
| `validation_report.md` | Code-to-manuscript alignment and implementation audit. |
| `figure_manifest.md` | Figure inventory and generation specifications. |
| `limitations.md` | Scope restrictions and unresolved methodological questions. |
| `contributing.md` | Contribution and development guidelines. |

---

## 8. Citation

If you use or discuss this framework, please cite the repository using the metadata provided in:

```text
CITATION.cff
```

**Author:** Lauro Gutiérrez Castro  
**ORCID:** [0009-0005-5207-9448](https://orcid.org/0009-0005-5207-9448)

The repository is currently a pre-release development snapshot. No formal release tag or published DOI has been assigned.

---

## 9. License

This repository is distributed under the **MIT License**.

See [`LICENSE`](LICENSE) for the complete license text.

External dependencies, including Python packages, Lean 4, and Mathlib, retain their respective upstream licenses.

---

## 10. Contributing

Contributions, methodological discussion, reproducibility reports, and implementation issues are welcome.

Please consult [`docs/contributing.md`](docs/contributing.md) before proposing changes.

Issues and contributions should distinguish between:

- Mathematical or theoretical concerns.
- Formalization and proof issues.
- Computational implementation problems.
- Simulation design and reproducibility issues.
- Empirical questions that require evidence beyond the present synthetic repository.

---

<p align="center">
  <strong>Mathematical structure. Measurement conditions. Reproducible computation.</strong>
</p>
