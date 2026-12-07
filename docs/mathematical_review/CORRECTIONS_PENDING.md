# Pending Manuscript Corrections (Identified in MathPowers & Lean Review)

*(Preserved as recommendations only; original LaTeX manuscript was NOT modified in this phase.)*

1. **[Mathematical precision — `08_simulacion_ADEMP.tex` / `06_propiedades_matematicas.tex`]:** Explicitly note that Scenario 3 uses $K_A = 15 < d = 16$, so full-space orthogonal detection holds almost surely for random $Q_w$ in $O(16)$ but would miss transformations restricted to $\mathrm{span}(A)^\perp$ (requiring $K_A \ge d$ for worst-case coverage).
2. **[Numerical stability — `06_propiedades_matematicas.tex`]:** Clarify that $\varepsilon_{\mathrm{tol}} = 10^{-12}$ in `rectitud_acotada` and `signo_dif_pasos` is an absolute double-precision threshold rather than a scale-relative tolerance.
3. **[Domain clarity — `06_propiedades_matematicas.tex`]:** Note that $h(s) = 0.5s^2$ satisfies $h'(s) > 0$ specifically on $s > 0$ (satisfied in Scenario 2), and that the discrete product $\hat{v}_s \cdot \hat{\omega} = \Delta Z / \Delta t$ holds algebraically for $\Delta s \neq 0$ even without $C^2$ regularity.
4. **[Statistical exchangeability — `06_propiedades_matematicas.tex` / `09_resultados.tex`]:** Explicitly note that observational noise in $Z_{pi}$ induces negative lag-1 correlation between consecutive $\Delta Z_{pi}$, violating strict i.i.d. exchangeability of $\rho_{pi}$ under $H_0$.

---

## Status Update (Verified 2026-12-06)

All four items above were subsequently implemented and verified without modifying the original baseline CSVs (`results/scenario_01..04/`) or the canonical Spanish manuscript:
- **Item 1 ($K_A=15 < d=16$ blind spot):** Verified in `src/simulation/simulacion_cierre.py` (`results/scenario_03_cierre/`, $N_{\mathrm{cal}}=5000$, $N_{\mathrm{val}}=2000$) and documented in `main_rev_matematica.tex`.
- **Item 2 (Scale-relative tolerances):** Replaced fixed `1e-12` thresholds in `src/metrics/metricas_trayectoria.py` (`normalizar_l2_esfera`, `rectitud_acotada`, `tortuosidad`, `cosenos_direccionales`, `signo_dif_pasos`) and verified in `test_escala_extrema`.
- **Item 3 ($s > 0$ domain & discrete telescoping identity):** Formalized in `TresTiempos/Temporal.lean` (`cuad_strictMonoOn_pos`, `telescopica_discreta`), verified in `test_telescopica_discreta_gauge`, and documented in `06_propiedades_matematicas.tex`.
- **Item 4 (Serial covariance $-\Sigma_\epsilon$):** Formalized probabilistically in `TresTiempos/Inference.lean` (`cov_diferencia_consecutiva_prob`) and evaluated with independent Monte Carlo null calibration in `results/scenario_04_cierre/`.
