# Figure Manifest

## 1. Simulation Result Figures (CSV-Driven Python, Active in English Manuscript)
| Figure in Manuscript | File(s) | Data Source & Generator Script | Manuscript Section | Function |
|---|---|---|---|---|
| **Figure 1** (`\ref{fig:esc1}`) | `figures/simulation_results/fig2_invariance_G.pdf` (`previews/*.png`) | `results/scenario_01/scenario_01_geometric_invariance.csv` via `src/visualization/generate_figures.py` | Section 8.1 | Heatmap of rank preservation ($\tau_B$) and sign reversal across $\mathcal{G}$ |
| **Figure 2** (`\ref{fig:contraejemplo}`) | `figures/simulation_results/fig1_counterexample_and_gauge.pdf` (`previews/*.png`) | `results/scenario_02/scenario_02_gauge_reparameterization.csv` via `src/visualization/generate_figures.py` | Section 8.2 | Ratio breakdown vs. $v_s \cdot \omega$ invariance and acceleration sign reversal |
| **Figure 3** (`\ref{fig:esc3}`) | `figures/simulation_results/fig3_anchor_drift.pdf` (`previews/*.png`) | `results/scenario_03/scenario_03_anchor_drift.csv` via `src/visualization/generate_figures.py` | Section 8.3 | Apparent subject displacement vs. direct anchor drift and $\tau_B$ |
| **Figure 4** (`\ref{fig:esc3-rango}`) | `figures/simulation_results/fig_scenario3_anchor_rank.{pdf,png}` | `results/scenario_03_closure/scenario_03_anchors_closure.csv` via `src/simulation/closure_simulation.py` | Section 8.3 | Anchor audit detection ($K_A=15$ vs. $K_A=20$) and $H_0$ stability across $\sigma_{\mathrm{null}}$ |
| **Figure 5** (`\ref{fig:esc4}`) | `figures/simulation_results/fig4_transition_power.pdf` (`previews/*.png`) | `results/scenario_04/scenario_04_power_transitions.csv` via `src/visualization/generate_figures.py` | Section 8.4 | Rejection rates under $H_0$ and $H_1$ ($\beta \in \{0.4, 0.8\}$) with 95% Wilson CIs |
| **Figure 6** (`\ref{fig:esc4-serial}`) | `figures/simulation_results/fig_scenario4_serial_calibration.{pdf,png}` | `results/scenario_04_closure/scenario_04_calibration_closure.csv` via `src/simulation/closure_simulation.py` | Section 8.4 | Independent validation under observational noise ($H_0$ Type I error and $H_1$ power) |

## 2. Historical Conceptual Diagrams (Archived in `figures/methodology/`, Inactive in Manuscript)
| Historical File(s) | Source | Status |
|---|---|---|
| `figures/methodology/diag1_geometria_G.{pdf,svg}` | `figures/methodology/sources/diag1_geometria_G.html` | Historical Spanish conceptual diagram (excluded from BRM manuscript) |
| `figures/methodology/diag2_gauge_temporal.{pdf,svg}` | `figures/methodology/sources/diag2_gauge_temporal.html` | Historical Spanish conceptual diagram (excluded from BRM manuscript) |
| `figures/methodology/diag3_anclajes_deriva.{pdf,svg}` | `figures/methodology/sources/diag3_anclajes_deriva.html` | Historical Spanish conceptual diagram (excluded from BRM manuscript) |
| `figures/methodology/diag4_transicion_inferencia.{pdf,svg}` | `figures/methodology/sources/diag4_transicion_inferencia.html` | Historical Spanish conceptual diagram (excluded from BRM manuscript) |
