# Scope and Limitations

1. **Synthetic Simulation Scope:** All simulations in `src/simulation/` use synthetic trajectories in $\mathbb{R}^{16}$ and $\mathbb{S}^{15}$. No human clinical narratives, diary corpora, or pretrained transformer encoders are evaluated in this repository.
2. **Procrustes Alignment:** Formulated as an optional conceptual diagnostic in the manuscript, but **not** implemented in `src/metrics/trajectory_metrics.py` or executed in the ADEMP scenarios.
3. **Baseline Noise Dependence of Anchor Thresholds:** In `closure_simulation.py`, the $H_0$ threshold $\tau_\Delta$ scales linearly with the assumed baseline noise $\sigma_{\mathrm{null}} \in \{10^{-5}, 10^{-4}, 10^{-3}\}$ and is not a universal constant.
4. **Construct Validity:** Establishing mathematical and statistical admissibility is necessary but not sufficient for empirical psychological construct validity, which requires dedicated validation on human longitudinal data.
