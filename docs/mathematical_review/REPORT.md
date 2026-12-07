# MathPowers Independent Mathematical Review Report

**Project:** *Tres tiempos* — Methodological Manuscript (*Behavior Research Methods*)  
**Reviewed Artifacts:** Canonical LaTeX manuscript (`manuscrito latex/main.tex`, `secciones/01_resumen.tex`–`13_disponibilidad.tex`), Python implementation (`src/metrics/metricas_trayectoria.py`, `src/simulation/simulacion_ademp.py`), and Lean 4 formalizations (`src/formal_verification/lean_verificacion.lean`, `formalizacion_extendida.lean`).

---

## 1. Executive Summary
The core algebraic and geometric propositions of the manuscript are **mathematically sound** under their stated Euclidean and $C^2$ assumptions. However, an independent MathPowers review identified **five mathematical subtleties and boundary discrepancies** between the continuous theory, the finite-sample/high-dimensional claims, and the numerical implementation:

1. **Dimensional blind spot in Scenario 3 ($K_A = 15 < d = 16$):** With $K_A < d$, $\mathrm{span}(A)^\perp$ has dimension $\ge 1$, so orthogonal transformations fixing $\mathrm{span}(A)$ (e.g., reflection across $\mathrm{span}(A)$) yield $\Delta A = 0$ and $\tau_B = 1$ even when subject trajectories change in $\mathrm{span}(A)^\perp$. The simulation succeeded only because random $O(16)$ matrices almost surely do not fix $\mathrm{span}(A)$.
2. **Scale-dependent numerical tolerance ($\varepsilon_{\mathrm{tol}} = 10^{-12}$):** In `rectitud_acotada` and `signo_dif_pasos`, a fixed absolute threshold $10^{-12}$ breaks exact scale invariance under extreme global rescaling $c \ll 1$ or $c \gg 1$ (e.g., scaling by $c = 10^{-13}$ collapses $S_{\mathrm{rect}}$ to `NaN`).
3. **Domain restriction for $h(s) = 0.5 s^2$:** Proposition §5.2 requires $h \in C^2(\mathbb{R}^+, \mathbb{R}^+)$ with $h'(s) > 0$. For $h(s) = 0.5s^2$, $h'(s) = s > 0$ holds only on $s > 0$ (strictly positive latent scale), which is satisfied in Scenario 2 (`t >= 0.5`, `s > 0`), whereas the discrete product identity $\hat{v}_s \cdot \hat{\omega} = \Delta Z / \Delta t$ holds algebraically whenever $\Delta s \neq 0$ without needing $C^2$ smoothness.
4. **Serial dependence in $Q_{pi}$ under observational noise:** Adjacent transitions $\Delta Z_{pi}$ and $\Delta Z_{p,i+1}$ share $Z_{pi}$, inducing negative lag-1 noise covariance under $Z_{\mathrm{obs}} = Z_{\mathrm{true}} + \epsilon$, violating strict i.i.d. exchangeability of $\rho_{pi}$ under $H_0$.
5. **Chord vs. geodesic concavity on $\mathbb{S}^{m-1}$:** Because $\phi(\theta) = 2\sin(\theta/2)$ is strictly concave on $[0, \pi]$, $L_{\mathrm{chord}} < L_{\mathrm{geodesic}}$ for non-trivial steps, and $S_{\mathrm{rect}}$ differs between chord and geodesic metrics outside the infinitesimal limit.
