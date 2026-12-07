
# Formal Verification (Lean 4.28.0 + Mathlib v4.28.0)

## Purpose

The mathematical framework combines geometric, temporal, and statistical properties that must remain internally consistent across its theoretical definitions, computational implementation, and inferential procedures.

Formal verification provides an additional layer of mathematical assurance by expressing selected claims as machine-checkable propositions. Using Lean 4 makes assumptions explicit, exposes logical dependencies, and allows proofs to be checked by a trusted proof kernel rather than relying exclusively on informal derivations or numerical tests.

**Lean 4 and Mathlib serve complementary purposes in this project.** Lean provides the formal language and verification environment needed to specify mathematical propositions and check their proofs. Mathlib supplies an extensive library of established mathematical structures, definitions, and theorems, allowing the project to formalize results involving geometry, calculus, algebra, combinatorics, and measure theory without unnecessarily rebuilding those foundations. This is particularly valuable in methodological research, where errors in mathematical assumptions or transformations can propagate into computational metrics and subsequent statistical interpretations.

## 1. Standalone Lean 4 Core

**Environment:** Lean 4.28.0 (`Init`), without a Mathlib dependency.

- **`src/formal_verification/lean_verification.lean`**: 5 theorems covering algebraic identities, scale invariance, temporal gauge invariance, product-difference decomposition, an anisotropic counterexample, and a two-step trajectory bound.

- **`src/formal_verification/extended_formalization.lean`**: 15 theorem declarations covering:
  - Two-dimensional chord and inner-product identities.
  - Orthogonal rotation and scale properties.
  - Anisotropic transformations and geometric counterexamples.
  - Temporal gauge invariance and acceleration sign reversal.
  - Spearman and Cox–Stuart finite-sample combinatorial limits.
  - The dimensional blind spot associated with insufficient anchor coverage ($K_A < d$).

Both files use Lean's standard environment without importing Mathlib. They contain no `sorry`, `admit`, or project-defined axioms. The extended formalization also includes `#print axioms` commands to inspect the dependencies of selected declarations.

## 2. Lean 4 + Mathlib Project

**Location:** `formalization/mathlib_project/`

The extended formalization uses Mathlib `v4.28.0` and is organized into three mathematical modules.

- **`TresTiempos/Geometry.lean`**: finite triangle inequality, bounded straightness $S_{\mathrm{rect}}\in[0,1]$, general linear-isometry invariance $O(E)$ (`LinearIsometry`), positive scale equivariance, and chord–geodesic identities on the unit sphere, including the strict inequality for distinct unit vectors.

- **`TresTiempos/Temporal.lean`**: continuous chain rule, $C^2$ temporal gauge acceleration transformation, strict monotonicity of $\frac{1}{2}s^2$ on $s>0$ (`StrictMonoOn`), and discrete telescoping identity.

- **`TresTiempos/Inference.lean`**: specific factorial and dyadic combinatorial significance thresholds, algebraic negative serial covariance identity, and a measure-theoretic covariance proposition under explicit integrability and moment assumptions (`cov_diferencia_consecutiva_prob`).

## 3. Verification Scope

The two formalization layers address different levels of mathematical abstraction.

The standalone Lean files focus on elementary algebraic properties, explicit counterexamples, and finite-sample constructions without requiring Mathlib.

The Mathlib project extends this work to more general mathematical structures, including normed spaces, inner product spaces, derivatives, trigonometric functions, and measure-theoretic results.

Formal verification applies only to the propositions actually declared and proved in the source files, under their stated assumptions. It does not independently establish empirical validity, clinical applicability, or the general validity of claims that remain outside the formalized scope.

The formalization should therefore be understood as a complement to computational testing, simulation, and empirical investigation, rather than a replacement for them.

## 4. Reproducibility

The Mathlib project pins Lean `v4.28.0` and Mathlib `v4.28.0`.

For installation, dependency management, and compilation instructions across Linux, macOS, and Windows, see:

[`formalization/mathlib_project/README.md`](../formalization/mathlib_project/README.md).
