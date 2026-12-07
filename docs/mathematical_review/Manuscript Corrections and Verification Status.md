
# Manuscript Corrections and Verification Status

The mathematical and computational review identified four methodological issues requiring clarification. Subsequent work addressed these issues through code revisions, formal proofs, unit tests, and synthetic Monte Carlo evaluation.

The following summary distinguishes between implemented corrections, formally established properties, and simulation-based evidence.

### 1. Anchor coverage and orthogonal subspace blind spots

**Manuscript references:** `08_simulacion_ADEMP.tex` / `06_propiedades_matematicas.tex`

Scenario 3 initially used $K_A=15$ anchors in an embedding space of dimension $d=16$. This configuration cannot provide full-dimensional anchor coverage.

The closure simulation constructed an adversarial orthogonal reflection acting in the orthogonal complement of the anchor span. Across 2,000 independent validation replicates, the direct anchor-displacement audit failed to detect this transformation, although the corresponding probe trajectories changed.

The complementary configuration with $K_A=20$ achieved full centered rank in all 2,000 validation replicates. The calibrated direct-displacement diagnostic detected all tested orthogonal rotations and similarities.

These results establish the practical importance of anchor coverage under the examined conditions. The observed detection rates are simulation results, not a general almost-sure detection guarantee.

**Implementation and evidence:**
- `src/simulation/closure_simulation.py`
- `results/scenario_03_closure/`
- `results/closure_summary.json`

### 2. Numerical stability under positive rescaling

**Manuscript reference:** `06_propiedades_matematicas.tex`

The trajectory implementation uses maximum-norm or maximum-step normalization before applying numerical tolerances in the principal scale-sensitive calculations.

This approach is implemented in `normalize_l2_sphere`, `bounded_straightness`, `tortuosity`, `directional_cosines`, and `step_diff_signs`.

The automated test `test_extreme_scale_stability` examines invariance across scaling factors ranging from $10^{-13}$ to $10^{13}$.

This correction should be understood as scale normalization in the specified trajectory calculations, rather than the removal of every absolute numerical threshold in the module. Additional absolute guards remain in auxiliary procedures, including `local_step_ratio` and `audit_anchors`.

**Implementation and evidence:**
- `src/metrics/trajectory_metrics.py`
- `tests/unit/test_metrics_and_simulation.py`

### 3. Temporal domain and discrete telescoping identity

**Manuscript reference:** `06_propiedades_matematicas.tex`

The temporal analysis clarifies the restricted domain on which the quadratic transformation

$$
h(s)=\frac{1}{2}s^2
$$

is strictly increasing: $s>0$.

This condition is satisfied by the positive latent-time construction used in Scenario 2 and is formally established in `TresTiempos/Temporal.lean`.

The discrete telescoping identity is also formalized independently of continuous $C^2$ regularity. Its algebraic derivation requires a nonzero latent-time increment; interpreting the expression as an observed rate additionally requires a nonzero observation-time interval, ensured by the strictly increasing timestamp construction.

**Implementation and evidence:**
- `formalization/mathlib_project/TresTiempos/Temporal.lean`
- `cuad_strictMonoOn_pos`
- `telescopica_discreta`
- `test_discrete_telescoping_gauge`

### 4. Serial dependence induced by observational noise

**Manuscript references:** `06_propiedades_matematicas.tex` / `09_resultados.tex`

Observational errors shared by consecutive first differences induce negative lag-1 cross-covariance between successive vector increments.

Under temporally independent observational errors with common covariance matrix $\Sigma_{\epsilon}$:

$$
\mathrm{Cov}(\Delta\epsilon_i, \Delta\epsilon_{i+1}) = -\Sigma_{\epsilon}.
$$

The measure-theoretic covariance identity has been formalized in Lean through `cov_diferencia_consecutiva_prob`, under explicit integrability, centering, and cross-moment assumptions.

The closure simulation additionally evaluates rank-based Monte Carlo calibration using an observational-noise generating mechanism, with independent calibration and validation samples:

- $N_{\mathrm{cal}}=5000$.
- $N_{\mathrm{val}}=2000$ per validation condition.

An important distinction is maintained: negative cross-covariance between vector increments does not, by itself, establish negative correlation between their scalar Euclidean norms. The dependence of interval speeds must be assessed under the specified data-generating mechanism.

**Implementation and evidence:**
- `formalization/mathlib_project/TresTiempos/Inference.lean`
- `cov_diferencia_consecutiva_prob`
- `src/simulation/closure_simulation.py`
- `results/scenario_04_closure/`
- `results/closure_summary.json`

---

## Reproducibility and preservation of baseline results

The closure simulations write their outputs to separate directories:

- `results/scenario_03_closure/`
- `results/scenario_04_closure/`

This preserves the separation between the original baseline scenario outputs and the subsequent closure analyses.

The repository's previous validation record reports SHA-256 comparisons for the original baseline CSV outputs. Those checksums should remain available as the audit trail for confirming their preservation.

The Spanish canonical manuscript is maintained separately from the public computational repository; its modification status is therefore documented through the manuscript's own version control rather than inferred from the GitHub repository.

