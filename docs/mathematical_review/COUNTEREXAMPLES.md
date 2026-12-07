# Counterexamples and Boundary Cases

## 1. Strict Order Inversion and $S_{\mathrm{rect}}$ Non-Invariance Under $\mathcal{G}_{\mathrm{diag}}$
- **Length inversion (`contraejemplo_inversion_orden_diag31`):** Let $Z^{(A)} = ((0,0), (1,0))$ ($L_A = 1$) and $Z^{(B)} = ((0,0), (0,2))$ ($L_B = 2$), so $L_A < L_B$. Under $T = \mathrm{diag}(3, 1)$, $L'_A = 3 > 2 = L'_B$, strictly reversing cohort rank order.
- **Straightness non-invariance (`contraejemplo_rectitud_no_invariante_diag`):** Let $Z^{(A)} = ((0,0), (1,0), (1,1))$ ($L_A = 2$, $D_A = \sqrt{2}$, $S_{\mathrm{rect}}^2 = 1/2$). Under $T = \mathrm{diag}(3,1)$, $L'_A = 4$ and $D'_A = \sqrt{10}$, yielding $(S'_{\mathrm{rect}})^2 = 10/16 = 5/8 \neq 1/2$. Thus $S_{\mathrm{rect}}$ is **not** invariant under $\mathcal{G}_{\mathrm{diag}}$.

## 2. Numerical Tolerance Non-Invariance Under Extreme Scaling
- In `src/metrics/metricas_trayectoria.py`, `rectitud_acotada` uses `L <= 1e-12` and `signo_dif_pasos` uses `tol = 1e-12`.
- **Counterexample:** For $Z$ with $L = 1$ and $\Delta\|\Delta Z\| = 5 \times 10^{-13}$, `signo_dif_pasos` returns `0.0`. Under global similarity $c = 10$, $c \cdot \Delta\|\Delta Z\| = 5 \times 10^{-12} > 10^{-12}$, returning `1.0` instead of `0.0`. Similarly, $c = 10^{-13}$ turns $S_{\mathrm{rect}} \in [0,1]$ into `NaN`.

## 3. Concave Temporal Reparameterization Sign Flip (`contraejemplo_gauge_concavo_invierte_signo`)
- Let $\omega = 2 > 0$, $\dot{\omega} = 1 > 0$, $h'(s) = 1 > 0$, and $h''(s) = -1 < 0$. Then $\dot{\widetilde{\omega}} = (-1)(2^2) + (1)(1) = -3 < 0$, reversing positive acceleration purely by reparameterization.

## 4. Dimensional Blind Spot in Anchor Audit when $K_A < d$ (`anclaje_punto_ciego_subespacio`)
- In Scenario 3, $K_A = 15 < d = 16$, so $\dim(\mathrm{span}(A)^\perp) \ge 1$.
- **Minimal 2D counterexample ($K_A = 1 < d = 2$):** Let anchor $A = (1, 0)$ and orthogonal reflection $Q = \mathrm{diag}(1, -1) \in O(2)$. Then $QA = A$ ($\Delta A = 0$, $\tau_B = 1$), yet trajectory point $Z = (0, 1) \in \mathrm{span}(A)^\perp$ transforms to $QZ = (0, -1) \neq Z$.
