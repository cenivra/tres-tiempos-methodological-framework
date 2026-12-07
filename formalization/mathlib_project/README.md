# Lean 4 + Mathlib (`v4.28.0`) Formalization — Tres Tiempos

![Lean 4 and Mathlib formalization](../../figures/lean-formalization-cover.jpg)

<p align="center">
  <strong>Formal verification of geometric, temporal, and inferential properties of the Tres Tiempos methodological framework.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Lean-4.28.0-5E5E5E" alt="Lean 4.28.0">
  <img src="https://img.shields.io/badge/Mathlib-v4.28.0-blue" alt="Mathlib v4.28.0">
  <img src="https://img.shields.io/badge/Status-Development-orange" alt="Development">
</p>

This project pins **Lean `v4.28.0`** (`lean-toolchain`) and **Mathlib `v4.28.0`** (`lakefile.toml` and `lake-manifest.json`), with zero embedded machine-specific paths.

## Structure

- **`TresTiempos/Geometry.lean`**: finite triangle inequality, bounded straightness $S_{\mathrm{rect}}\in[0,1]$, general orthogonal invariance $O(E)$ using `LinearIsometry`, positive scale equivariance, and chord–geodesic identities on the unit sphere.

- **`TresTiempos/Temporal.lean`**: continuous chain rule, $C^2$ temporal gauge transformation, strict monotonicity of $\frac{1}{2}s^2$ on $s>0$, and discrete telescoping identity.

- **`TresTiempos/Inference.lean`**: combinatorial significance threshold results based on $1/m!$ and $2/2^k$, algebraic negative serial covariance identity, and a measure-theoretic covariance proposition under explicit integrability and moment assumptions.

## Standard Installation (Linux, macOS, or Short Windows Paths)

From the repository root:

```bash
cd formalization/mathlib_project
lake exe cache get
lake build TresTiempos
```

## Windows Long-Path Installation

To avoid the traditional 260-character `MAX_PATH` limitation, particularly when working in cloud-synchronized directories, run:

```powershell
cd formalization/mathlib_project
.\setup_mathlib.ps1 -FetchCache
lake --packages=packages.local.json build TresTiempos
```

The `setup_mathlib.ps1` script clones dependencies into a short local directory (`$env:USERPROFILE\.elan\pkgs_v4_28_0` by default, configurable through `-PackagesDir`) and generates `packages.local.json`.

This approach avoids embedding repository-specific absolute paths in the canonical formalization configuration.
