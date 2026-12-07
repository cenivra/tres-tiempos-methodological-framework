# Reproducibility Instructions

## 1. Environment Setup
Verified on Python 3.13 / 3.14 with pinned dependencies in `environments/requirements.txt`:
- `numpy==2.5.4`
- `scipy==1.18.1`
- `pandas==2.3.3`
- `matplotlib==3.11.2`

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r environments/requirements.txt
```

## 2. Running Unit Tests (Fast Verification, < 1 s)
```bash
python -m unittest discover -s tests/unit -v
```

## 3. Running Optional Formal Verification (Lean 4.28.0)
```powershell
.\tests\formal\run_lean_check.ps1
```

## 4. Regenerating Vector Figures from Verified CSVs (< 5 s)
```bash
python src/visualization/generate_figures.py
```
Outputs vector PDFs to `figures/simulation_results/` and 300 DPI PNGs to `figures/previews/`.

## 5. Re-running the Full ADEMP Monte Carlo Simulation (~2 min on CPU)
```bash
python src/simulation/simulacion_ademp.py
```
Uses `MASTER_SEED = 20261203` with `SeedSequence([20261203, scenario_id, cell_id, rep_id])` and `N_REP = 200` replications per cell. The script writes each scenario's CSV to its corresponding directory under `results/scenario_01/` through `results/scenario_04/`, matching the curated archive.
