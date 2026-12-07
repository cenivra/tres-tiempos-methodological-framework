# Formal Verification (Lean 4.28.0 + Mathlib v4.28.0)

Formal verification is organized in two complementary layers:

1. **Standalone Lean 4 Core (`Init`, zero Mathlib dependency):**
   - `src/formal_verification/lean_verification.lean` (5 algebraic and counterexample theorems).
   - `src/formal_verification/extended_formalization.lean` (14 declarations covering 2D chord-cosine identities, scale invariance, diagonal counterexamples, gauge invariance/sign-reversal, Spearman/Cox–Stuart combinatorial bounds, and the $K_A < d$ subspace blind spot).
   - All theorems compile with zero `sorry`, zero `admit`, and only standard Lean axioms (`propext`, `Quot.sound`, or constructive `decide`).

2. **Mathlib `v4.28.0` Project (`formalization/mathlib_project/`):**
   - `TresTiempos/Geometry.lean`: finite triangle inequality $0 \le D \le L$, $S_{\mathrm{rect}} \in [0, 1]$, general $O(E)$ linear isometry invariance (`LinearIsometry`), positive scale equivariance, and exact chord-geodesic identity $d_{\mathrm{ch}} = 2\sin(d_{\mathrm{ang}}/2) < d_{\mathrm{ang}}$ on $\mathbb{S}^{m-1}$.
   - `TresTiempos/Temporal.lean`: continuous chain rule, $C^2$ gauge acceleration transformation, `StrictMonoOn` of $\frac{1}{2}s^2$ on $s > 0$, and discrete telescoping identity.
   - `TresTiempos/Inference.lean`: factorial and dyadic combinatorial bounds, algebraic negative serial covariance identity, and probabilistic proposition on a measure space $(\Omega, \mathbb{P})$ (`cov_diferencia_consecutiva_prob`).

See `formalization/mathlib_project/README.md` for build instructions on Linux, macOS, and Windows.
