# Data Dictionary

All datasets in `results/` are 100% synthetic outputs from `src/simulation/ademp_simulation.py` (`N_REP = 200`, `MASTER_SEED = 20261203`) and `src/simulation/closure_simulation.py` (`N_cal = 5000`, `N_val = 2000`, `MASTER_SEED = 20261206`).

## 1. `results/scenario_01/scenario_01_geometric_invariance.csv` (48 rows)
- `scenario` (str): Scenario label (`Scenario 1 (Group G)`).
- `condition` (str): Transformation group condition (`Orthogonal O(d)`, `Global similarity cQ (c=2.5)`, `Cohort similarity c_p Q`, `Cohort similarity c_p Q + L2 Norm (S^{d-1})`, `Pure diagonal G_diag (kappa=10)`, `Anisotropic linear DQ (kappa=10)`).
- `metric` (str): Metric evaluated (`Length L (cohort tau_B)`, `Displacement D (cohort tau_B)`, `Straightness S=D/L (cohort tau_B)`, `Mean speed rho_bar (cohort tau_B)`, `Directional cosine (within tau_B)`, `Step rank order ||Delta Z|| (within tau_B)`, `Local ratio (cohort tau_B)`, `Step-diff sign reversal`).
- `mean` (float): Monte Carlo mean across `N_REP = 200` replications (Kendall $\tau_B \in [-1, 1]$ or reversal proportion $\in [0, 1]$).
- `mc_se` (float): Monte Carlo standard error ($\mathrm{SD} / \sqrt{200}$).
- `mc_ci_low`, `mc_ci_high` (float): Normal-approximation 95% MC confidence interval bounds.
- `p025`, `p975` (float): Empirical 2.5th and 97.5th percentiles across replications.
- `n_nan` (int): Count of `NaN` replications (`0` across all rows).

## 2. `results/scenario_02/scenario_02_gauge_reparameterization.csv` (9 rows)
- `condition` (str): Temporal gauge function (`Affine h(s)=2s+1 (h''=0)`, `Concave h(s)=log(1+2s) (h''<0)`, `Convex h(s)=0.5*s^2 (h''>0)`).
- `metric` (str): Relative ratio error, discrete acceleration sign reversal rate, or max discrete product error $v_s \cdot \omega$.
- `mean`, `mc_se`, `mc_ci_low`, `mc_ci_high`, `p025`, `p975`, `n_nan`: Same definitions as Scenario 1 (`n_nan = 0`).

## 3. `results/scenario_03/scenario_03_anchor_drift.csv` (15 rows)
- `condition` (str): Drift condition (`No drift, static state`, `No drift, genuine change (specificity)`, `Orthogonal drift Q_w (inter-wave isometry)`, `Calibration drift delta=0.15`, `Calibration drift delta=0.40`).
- `metric` (str): Direct anchor displacement, pairwise anchor $\tau_B$, or observed subject displacement $\|Z_2 - Z_1\|$.
- `mean`, `mc_se`, `mc_ci_low`, `mc_ci_high`, `p025`, `p975`, `n_nan`: Same definitions as Scenario 1 (`n_nan = 0`).

## 4. `results/scenario_03_closure/scenario_03_anchors_closure.csv` (18 rows) & `scenario_03_spectral_K20.csv` (2000 rows)
- `sigma_null`, `threshold_tau`, `K_A`, `condition`, `n_cal` (`5000`), `n_val` (`2000`), `detections`, `detection_rate`, `mcse`, `wilson_low`, `wilson_high`, `delta_A_median`, `delta_A_p05`, `delta_A_p95`.
- `scenario_03_spectral_K20.csv`: `rep`, `centered_rank_20`, `sigma_max_20`, `sigma_min_20`, `kappa_2_20`.

## 5. `results/scenario_04/scenario_04_power_transitions.csv` (30 rows)
- `n_p` (int): Number of observations per trajectory ($5, 8, 12, 20, 50$).
- `transitions` (int): Number of transitions ($n_p - 1$).
- `condition` (str): Effect regime (`H0 (beta=0.0)`, `H1 moderate (beta=0.4)`, `H1 strong (beta=0.8)`).
- `metric` (str): Test (`Spearman on rho_pi (n_p-1)` or `Cox-Stuart disjoint pairs (calibrated)`).
- `mean`, `mc_se`, `wilson_ci_low`, `wilson_ci_high`: Rejection proportion at $\alpha = 0.05$, binomial MCSE, and 95% Wilson score CI bounds.

## 6. `results/scenario_04_closure/scenario_04_calibration_closure.csv` (180 rows)
- `n_p`, `d` (`16`), `regime` (`independent_increments`, `observational_noise`), `beta` (`0.0`, `0.4`, `0.8`), `method` (`Spearman_asymptotic`, `Spearman_MC_strict`, `Spearman_MC_midp`, `CoxStuart_exact`, `CoxStuart_MC_strict`, `CoxStuart_MC_midp`), `n_cal` (`5000`), `n_val` (`2000`), `rejections`, `rejection_rate`, `mcse`, `wilson_low`, `wilson_high`, `mean_serial_corr_lag1`.

## 7. Summary JSON Files
- `results/ademp_summary.json`: Baseline ADEMP metadata (`master_seed`, `replicates_per_cell`, `total_time_sec`, `environment`, `total_nans`).
- `results/closure_summary.json`: Closure ADEMP metadata, $H_0$ thresholds, spectral summaries, and serial calibration quantiles.
