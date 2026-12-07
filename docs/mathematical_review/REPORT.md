# MathPowers Independent Mathematical Review Report

**Project:** *Tres tiempos* — Methodological Manuscript under preparation for *Behavior Research Methods*.

**Reviewed artifacts:** Canonical LaTeX manuscript (`manuscrito latex/main.tex`, `secciones/01_resumen.tex`–`13_disponibilidad.tex`); Python implementation (`src/metrics/metricas_trayectoria.py`, `src/simulation/simulacion_ademp.py`); and Lean 4 formalizations (`src/formal_verification/lean_verificacion.lean`, `formalizacion_extendida.lean`).

---

## 1. Executive Summary

The independent MathPowers review found the manuscript's principal algebraic and geometric propositions to be mathematically sound under their stated Euclidean and differentiability assumptions. The review also identified five mathematical subtleties requiring careful distinction between theoretical properties, finite-sample and high-dimensional conditions, and their numerical implementation.

These findings concern the scope and conditions under which the proposed results hold; they do not invalidate the overall methodological framework.

1. **Dimensional blind spot in Scenario 3 ($`K_A = 15 < d = 16`$):** When the number of anchors is smaller than the embedding dimension, their span cannot cover the entire embedding space. In particular, $\mathrm{span}(A)^\perp$ has dimension of at least one. Consequently, an orthogonal transformation that fixes $\mathrm{span}(A)$ while modifying its orthogonal complement can produce zero direct anchor displacement ($\Delta A = 0$) and perfect pairwise rank agreement ($`\tau_B = 1`$), even when subject trajectories change outside the observed anchor span. Randomly sampled transformations from $O(16)$ are almost surely not restricted to this undetected subgroup. Thus, successful detection under generic random rotations does not establish worst-case detection capability. Full-dimensional coverage requires $`K_A \geq d`$, together with the appropriate rank condition.

2. **Scale dependence of numerical tolerances ($\varepsilon_{\mathrm{tol}}=10^{-12}$).** The original implementation of `rectitud_acotada` and `signo_dif_pasos` used fixed absolute numerical thresholds. Such thresholds can compromise exact scale invariance under extreme positive rescaling, particularly when values approach the tolerance boundary. For example, scaling by $c=10^{-13}$ can cause a valid straightness calculation to return `NaN` because of the absolute degeneracy threshold. This distinguishes the mathematical invariance of the functional from the numerical behavior of its implementation.

3. **Domain restriction for $h(s)=0.5s^2$.** The temporal proposition assumes $h\in C^2(\mathbb{R}^{+},\mathbb{R}^{+})$ and $h'(s)>0$. For the quadratic transformation, $h'(s)=s$, so strict monotonicity holds specifically on $s>0$. This condition is satisfied by the latent-time construction used in Scenario 2, where $t\geq0.5$ and $s>0$. Separately, the discrete product identity $\hat{v}_s\cdot\hat{\omega}=\Delta Z/\Delta t$ follows algebraically when $\Delta s\neq0$ and does not require continuous $C^2$ regularity.

4. **Serial dependence in transition units ($Q_{pi}$) under observational noise.** Consecutive displacement vectors, $\Delta Z_{pi}$ and $\Delta Z_{p,i+1}$, share the intermediate observation $Z_{pi}$. Under the observational model $Z_{\mathrm{obs}}=Z_{\mathrm{true}}+\epsilon$, this shared error contribution induces negative lag-1 covariance between successive noise differences. Consequently, the independence and exchangeability assumptions underlying conventional i.i.d. calibration of interval speeds $\rho_{pi}$ cannot be taken for granted under $H_0$. Their validity must be examined under the specified observational-noise structure.

5. **Chord–geodesic distinction on $\mathbb{S}^{m-1}$.** The relationship between Euclidean chord distance and angular geodesic distance is governed by the strictly concave function $\phi(\theta)=2\sin(\theta/2)$ on $[0,\pi]$. Thus, for non-zero angular steps, chord distances are strictly smaller than their corresponding geodesic distances. Summing these distances produces different path-length functionals, and the resulting straightness indices generally differ except in the infinitesimal-step limit. This distinction is important when interpreting trajectory measures computed using Euclidean chord geometry versus spherical geodesic geometry.
