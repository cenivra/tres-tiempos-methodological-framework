# Lean 4 + Mathlib (`v4.28.0`) Formalization — Tres Tiempos

This project pins **Lean `v4.28.0`** (`lean-toolchain`) and **Mathlib `v4.28.0`** (`lakefile.toml` and `lake-manifest.json`) with zero embedded machine-specific paths.

## Structure
- `TresTiempos/Geometry.lean`: finite triangle inequality, boundedness $S_{\mathrm{rect}}\in[0,1]$, general orthogonal invariance $O(E)$ (`LinearIsometry`), scale equivariance, chord-geodesic identity $d_{\mathrm{ch}} = 2\sin(d_{\mathrm{ang}}/2)$, and strict bound $d_{\mathrm{ch}} < d_{\mathrm{ang}}$.
- `TresTiempos/Temporal.lean`: continuous chain rule, $C^2$ gauge transformation, `StrictMonoOn` of $\frac{1}{2}s^2$ on $s > 0$, and discrete telescoping identity.
- `TresTiempos/Inference.lean`: combinatorial bounds ($1/m!$ and $2/2^k$), algebraic negative serial covariance identity, and probabilistic proposition on a measure space $(\Omega, \mathbb{P})$ (`cov_diferencia_consecutiva_prob`).

## Standard Installation (Linux, macOS, or Short Windows Paths)
```bash
cd formalization/mathlib_project
lake exe cache get
lake build TresTiempos
```

## Windows Long-Path Installation (Avoiding the 260-Character `MAX_PATH` Limit)
If the repository resides in a long path (e.g., cloud-synced drives), run:
```powershell
cd formalization/mathlib_project
.\setup_mathlib.ps1 -FetchCache
lake --packages=packages.local.json build TresTiempos
```
The `setup_mathlib.ps1` script clones dependencies into a short local directory (`$env:USERPROFILE\.elan\pkgs_v4_28_0` by default, configurable via `-PackagesDir`), generates `packages.local.json` (gitignored), and leaves `lakefile.toml` and `lake-manifest.json` untouched. It never disables TLS verification or modifies global Git configuration.
