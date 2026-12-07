# Simulation Design (ADEMP Protocol)

The synthetic Monte Carlo simulation (`src/simulation/simulacion_ademp.py`) follows the ADEMP framework (Morris, White, & Crowther, 2019) using `N_REP = 200` independent synthetic replications per cell and deterministic `numpy.random.SeedSequence([20261203, scenario_id, cell_id, rep_id])` streams.

| Scenario | Generating Mechanism ($d = m = 16$) | Conditions Evaluated | Performance Measures |
|---|---|---|---|
| **Scenario 1** (`scenario_01`) | $P = 40$ accumulated Gaussian random walks, $n_p = 10$, $\Delta t \sim U(1, 5)$ | $O(d)$, global $2.5Q$, cohort $c_p Q$ ($c_p \sim U(0.5,3.0)$), $c_p Q$ + $\mathbb{S}^{15}$ normalization, pure $\mathcal{G}_{\mathrm{diag}}$ ($\kappa=10$), anisotropic $\Lambda Q$ ($\kappa=10$) | Mean $\tau_B$, MCSE, 95% MC CI, sign-inversion rate |
| **Scenario 2** (`scenario_02`) | Noisy discrete trajectories $Z(s) = 2s + \epsilon$, $\epsilon \sim \mathcal{N}(0, 0.05^2)$, $n_p = 15$, $s(t) = at + \frac{1}{2}bt^2$ | Affine ($2s+1$), concave ($\log(1+2s)$), convex ($0.5s^2$) | Relative ratio error, discrete acceleration sign-inversion rate, max error of $\hat{v}_s \cdot \hat{\omega}$ |
| **Scenario 3** (`scenario_03`) | $K_A = 15$ fixed anchors in $\mathbb{R}^{16}$ | Static no-drift, real trajectory change ($\|Z_2-Z_1\|\approx 1.5$), orthogonal rotation $Q_w$, anisotropic drift $\delta \in \{0.15, 0.40\}$ | Direct anchor displacement, pairwise $\tau_B$, observed $\|Z_2-Z_1\|$ |
| **Scenario 4** (`scenario_04`) | Full trajectories with $\Delta t \sim U(1,4)$, speed $\propto \exp(\beta t_{\mathrm{std}})$, observational noise | $\beta \in \{0.0, 0.4, 0.8\}$, $n_p \in \{5, 8, 12, 20, 50\}$ comparing asymptotic Spearman $\rho$ vs. calibrated disjoint-pair Cox–Stuart | Rejection rate ($\alpha = 0.05$), MCSE, 95% Wilson CI |
