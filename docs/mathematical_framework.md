# Mathematical Framework Summary

This document summarizes the formal definitions and properties implemented in `src/metrics/metricas_trayectoria.py` and verified algebraically in `src/formal_verification/lean_verificacion.lean`.

## 1. Transition Unit ($Q_{pi}$) and Trajectory Functionals
For an individual $p$ observed at strictly increasing timestamps $t^{\mathrm{obs}}_{p1} < \dots < t^{\mathrm{obs}}_{pn_p}$ with projected vectors $Z_{pi} \in \mathbb{R}^m$:
- Transition unit: $Q_{pi} = (Y_{p,i-1}, Y_{pi}, \Delta t^{\mathrm{obs}}_{pi}, \Delta Z_{pi})$ for $i = 2, \dots, n_p$ ($n_p - 1$ transitions).
- Total path length: $L = \sum_{i=2}^{n_p} \|\Delta Z_{pi}\|_2$.
- Net displacement: $D = \|Z_{pn_p} - Z_{p1}\|_2$.
- Bounded straightness: $S_{\mathrm{rect}} = D / L \in [0, 1]$ for $L > 10^{-12}$ (returning `NaN` when $L \le 10^{-12}$, and $S_{\mathrm{rect}} = 0$ when $D = 0, L > 0$).
- Mean transition speed: $\rho_{pi} = \|\Delta Z_{pi}\|_2 / \Delta t^{\mathrm{obs}}_{pi}$.
- Directional cosine: $\cos\theta_{pi}$ between consecutive non-null steps $\Delta Z_{p,i-1}$ and $\Delta Z_{pi}$.

## 2. Transformation Groups and Scale Levels
- **Orthogonal $O(m)$:** $L, D, S_{\mathrm{rect}}, \rho_{pi}, \bar{\rho}_p, \cos\theta_{pi}$ are strictly invariant; $\Delta Z_{pi}$ is covariant.
- **Global similarity $\mathcal{G}_{\mathrm{sim}} = \{cQ\}$:** $L, D, \bar{\rho}_p$ are scale-equivariant (ratio scale); $S_{\mathrm{rect}}, \cos\theta_{pi}, \mathrm{rank}(\|\Delta Z_{pi}\|_2)$, and $\mathrm{sgn}(\Delta\|\Delta Z_{pi}\|_2)$ are strictly invariant.
- **Cohort similarity $\mathcal{G}_{\mathrm{sim}}^P$ ($c_p Q$):** $L, D, \bar{\rho}_p$ lose inter-subject rank order; $\ell_2$ projection onto $\mathbb{S}^{m-1}$ absorbs $c_p$ only when no prior translation ($b_p \neq 0$) occurs. On $\mathbb{S}^{m-1}$, metrics operate on Euclidean chord distance ($\|u-v\|_2 = 2\sin(d_{\mathrm{ang}}/2)$).
- **Anisotropic $\mathcal{G}_{\mathrm{diag}}, \Lambda Q$ ($\kappa > 1$):** All Euclidean functionals become coordinate-dependent (including after $\mathbb{S}^{m-1}$ normalization).

## 3. Temporal Gauge Freedom and Anchor Audit
- **Gauge identity:** Under smooth increasing $\widetilde{s} = h(s)$ ($h \in C^2, h' > 0$), $\mathrm{d}Z/\mathrm{d}t_{\mathrm{obs}} = v_s \cdot \omega = \widetilde{v}_s \cdot \widetilde{\omega}$ is invariant, whereas $\dot{\widetilde{\omega}} = h''(s)\omega^2 + h'(s)\dot{\omega}$ preserves acceleration signs and speed ratios **only** under the affine subgroup ($h'' \equiv 0$).
- **Anchor audit:** Combines relative Frobenius displacement $\|A_w - A_1\|_F / \|A_1\|_F$ (detects inter-wave rotations $Q_w$ and translations) with intra-wave pairwise Kendall $\tau_B$.
