# Technical Validation Report and Code–Manuscript Discrepancy Log

## 1. Executed Verifications
- **Unit test suite (`tests/unit/test_metricas_y_simulacion.py`):** The previously recorded run passed 8/8 tests (`OK` in `0.049 s`, including degenerate boundary cases $D=0, L>0$, $L=0$, and zero-row `normalizar_l2_esfera`). The current test module defines 11 test methods; rerun the suite before treating that historical result as current.
- **Formal verification (`src/formal_verification/lean_verificacion.lean`):** Compiled with `lean.exe` v4.28.0 (`exit code 0`, zero `sorry`, zero `admit`, zero extra axioms) verifying 5 core algebraic theorems.
- **Synthetic ADEMP simulation (`src/simulation/simulacion_ademp.py`):** CSVs in `results/scenario_01..04/` verified SHA-256 identical to the original `N_REP = 200`, `MASTER_SEED = 20261203` outputs.
- **Vector figure regeneration (`src/visualization/generate_figures.py`):** Regenerates `fig1`–`fig4` directly from `results/scenario_01..04/*.csv`.

## 2. Discrepancies & Fixes Logged

1. **Zero-vector handling in `normalizar_l2_esfera` (FIXED in `REPOSITORIO_GITHUB`):** Previously returned zero vectors outside $\mathbb{S}^{d-1}$ for norms $\le 10^{-12}$; updated in `src/metrics/metricas_trayectoria.py` to return `NaN` rows consistently with `rectitud_acotada` and `cosenos_direccionales`, with a dedicated unit test.
2. **Legacy plotting & path mismatch in `simulacion_ademp.py` (FIXED in `REPOSITORIO_GITHUB`):** Removed redundant `generar_figuras()` (`-111` lines), aligned CSV outputs to `results/scenario_01..04/`, and added `escenario_4` NaN tracking to `resumen_ademp.json`.
3. **Procrustes alignment not implemented in code (PENDING):** The manuscript recommends orthogonal Procrustes alignment when $\|A_w - A_1\|_F / \|A_1\|_F > 0$ and $\tau_B \approx 1$. Currently, `metricas_trayectoria.py` implements `auditoria_anclajes` (diagnostic detection only) without a Procrustes solver.
4. **Exact permutation test for Spearman (PENDING):** The manuscript recommends exact permutation $p$-values for $n_p \le 12$, whereas `simulacion_ademp.py` Scenario 4 evaluates `scipy.stats.spearmanr` (asymptotic $t$) and disjoint-pair Cox–Stuart.
