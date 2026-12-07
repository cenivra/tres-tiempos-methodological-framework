"""
ademp_simulation.py
-------------------
Synthetic Monte Carlo simulation under the ADEMP framework
(Morris, White, & Crowther, 2019) to evaluate mathematical and statistical
properties of admissible metrics, gauge freedom, instrumental invariance
auditing, and statistical power in transition units Q_pi.

All data are 100% synthetic (no clinical or external participant data are used).
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
from scipy.stats import binomtest, spearmanr

BASE_DIR = Path(__file__).resolve().parents[2]
METRICS_DIR = BASE_DIR / "src" / "metrics"
if str(METRICS_DIR) not in sys.path:
    sys.path.insert(0, str(METRICS_DIR))

from trajectory_metrics import (
    audit_anchors,
    bounded_straightness,
    directional_cosines,
    interval_speeds,
    local_step_ratio,
    net_displacement,
    normalize_l2_sphere,
    random_orthogonal_matrix,
    step_diff_signs,
    step_rank_order,
    total_path_length,
)

OUT_RES = BASE_DIR / "results"
for sub in ("scenario_01", "scenario_02", "scenario_03", "scenario_04"):
    (OUT_RES / sub).mkdir(parents=True, exist_ok=True)

N_REP = 200
MASTER_SEED = 20261203


def _fast_kendall_b(x: np.ndarray, y: np.ndarray) -> float:
    """Vectorized Kendall tau-b for short vectors (without scipy overhead)."""
    dx = np.sign(x[:, None] - x[None, :])
    dy = np.sign(y[:, None] - y[None, :])
    iu = np.triu_indices(len(x), k=1)
    dx_u, dy_u = dx[iu], dy[iu]
    num = np.sum(dx_u * dy_u)
    n1 = np.sum(dx_u != 0)
    n2 = np.sum(dy_u != 0)
    denom = np.sqrt(n1 * n2)
    return float(num / denom) if denom > 0 else float("nan")


def _spawn_rng(scenario_id: int, cell_id: int, rep_id: int) -> np.random.Generator:
    ss = np.random.SeedSequence([MASTER_SEED, scenario_id, cell_id, rep_id])
    return np.random.default_rng(ss)


def _mc_summary(arr: np.ndarray) -> dict[str, float]:
    """Compute mean, MCSE, 95% Monte Carlo CI of the mean, and 2.5%-97.5% percentiles."""
    arr = np.asarray(arr, dtype=float)
    n_nan = int(np.sum(np.isnan(arr)))
    valid = arr[~np.isnan(arr)]
    if valid.size == 0:
        return {
            "mean": float("nan"),
            "mc_se": float("nan"),
            "mc_ci_low": float("nan"),
            "mc_ci_high": float("nan"),
            "p025": float("nan"),
            "p975": float("nan"),
            "n_nan": n_nan,
        }
    m = float(np.mean(valid))
    sd = float(np.std(valid, ddof=1)) if valid.size > 1 else 0.0
    mcse = sd / np.sqrt(valid.size)
    return {
        "mean": m,
        "mc_se": float(mcse),
        "mc_ci_low": float(m - 1.96 * mcse),
        "mc_ci_high": float(m + 1.96 * mcse),
        "p025": float(np.percentile(valid, 2.5)),
        "p975": float(np.percentile(valid, 97.5)),
        "n_nan": n_nan,
    }


def _wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson confidence interval for proportions."""
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    denom = 1.0 + (z**2) / n
    center = (p + (z**2) / (2 * n)) / denom
    radius = (z * np.sqrt((p * (1 - p) / n) + (z**2) / (4 * n**2))) / denom
    return float(max(0.0, center - radius)), float(min(1.0, center + radius))


def generate_synthetic_trajectories(
    P: int,
    n_p: int,
    d: int,
    rng: np.random.Generator,
) -> tuple[list[np.ndarray], list[np.ndarray]]:
    """Generate P synthetic trajectories with heterogeneous amplitudes and orientations."""
    trajs, times = [], []
    for p in range(P):
        dt = rng.uniform(1.0, 5.0, size=n_p - 1)
        t = np.concatenate([[0.0], np.cumsum(dt)])
        scale_p = rng.uniform(0.5, 2.5)
        steps = rng.normal(0.0, 1.0, size=(n_p - 1, d))
        if p % 2 == 0:
            steps[:, 0] *= 3.0
            steps[:, 1:] *= 0.4
        else:
            steps[:, -1] *= 3.0
            steps[:, :-1] *= 0.4
        steps = steps * (scale_p / np.sqrt(d))
        Z = np.vstack([np.zeros(d), np.cumsum(steps, axis=0)])
        trajs.append(Z)
        times.append(t)
    return trajs, times


# ---------------------------------------------------------------------------
# SCENARIO 1: Transformations under G and spherical geometry S^{d-1}
# ---------------------------------------------------------------------------
def run_scenario_1() -> pd.DataFrame:
    P, n_p, d = 40, 10, 16
    conditions = [
        ("Orthogonal O(d)", "O(d)", 1.0, False, False),
        ("Global similarity cQ (c=2.5)", "G_sim_global", 1.0, False, False),
        ("Cohort similarity c_p Q", "G_sim_indiv", 1.0, True, False),
        ("Cohort similarity c_p Q + L2 Norm (S^{d-1})", "G_sim_indiv", 1.0, True, True),
        ("Pure diagonal G_diag (kappa=10)", "G_diag_puro", 10.0, False, False),
        ("Anisotropic linear DQ (kappa=10)", "GL_aniso", 10.0, False, False),
    ]
    rows = []
    for cell_id, (name, kind, kappa, indiv_scale, l2_norm) in enumerate(conditions):
        buckets: dict[str, list[float]] = {
            "Length L (cohort tau_B)": [],
            "Displacement D (cohort tau_B)": [],
            "Straightness S=D/L (cohort tau_B)": [],
            "Mean speed rho_bar (cohort tau_B)": [],
            "Directional cosine (within tau_B)": [],
            "Step rank order ||Delta Z|| (within tau_B)": [],
            "Local ratio (cohort tau_B)": [],
            "Step-diff sign reversal": [],
        }
        for r in range(N_REP):
            rng = _spawn_rng(1, cell_id, r)
            trajs, times = generate_synthetic_trajectories(P, n_p, d, rng)
            Q = random_orthogonal_matrix(d, rng)
            eigs = np.geomspace(kappa, 1.0, num=d)
            if kind == "O(d)":
                T_base = Q
            elif kind == "G_sim_global":
                T_base = 2.5 * Q
            elif kind == "G_sim_indiv":
                T_base = Q
            elif kind == "G_diag_puro":
                T_base = np.diag(eigs)
            else:
                T_base = np.diag(eigs) @ Q

            L0, D0, S0, rho0, raz0 = [], [], [], [], []
            L1, D1, S1, rho1, raz1 = [], [], [], [], []
            tau_cos_intra, tau_rank_intra, sign_rev = [], [], []
            for p in range(P):
                Z = trajs[p]
                t = times[p]
                c_p = rng.uniform(0.5, 3.0) if indiv_scale else 1.0
                Zp = (c_p * (T_base @ Z.T)).T
                Z_eval = normalize_l2_sphere(Z + 2.0) if l2_norm else Z
                Zp_eval = normalize_l2_sphere((c_p * (T_base @ (Z + 2.0).T)).T) if l2_norm else Zp

                L0.append(total_path_length(Z_eval))
                D0.append(net_displacement(Z_eval))
                S0.append(bounded_straightness(Z_eval))
                rho0.append(float(np.mean(interval_speeds(Z_eval, t))))
                raz0.append(local_step_ratio(Z_eval, -1, 0))

                L1.append(total_path_length(Zp_eval))
                D1.append(net_displacement(Zp_eval))
                S1.append(bounded_straightness(Zp_eval))
                rho1.append(float(np.mean(interval_speeds(Zp_eval, t))))
                raz1.append(local_step_ratio(Zp_eval, -1, 0))

                tau_cos_intra.append(_fast_kendall_b(directional_cosines(Z_eval), directional_cosines(Zp_eval)))
                tau_rank_intra.append(_fast_kendall_b(step_rank_order(Z_eval), step_rank_order(Zp_eval)))
                sign_rev.append(float(np.mean(step_diff_signs(Z_eval) != step_diff_signs(Zp_eval))))

            buckets["Length L (cohort tau_B)"].append(_fast_kendall_b(np.array(L0), np.array(L1)))
            buckets["Displacement D (cohort tau_B)"].append(_fast_kendall_b(np.array(D0), np.array(D1)))
            buckets["Straightness S=D/L (cohort tau_B)"].append(_fast_kendall_b(np.array(S0), np.array(S1)))
            buckets["Mean speed rho_bar (cohort tau_B)"].append(_fast_kendall_b(np.array(rho0), np.array(rho1)))
            buckets["Local ratio (cohort tau_B)"].append(_fast_kendall_b(np.array(raz0), np.array(raz1)))
            buckets["Directional cosine (within tau_B)"].append(float(np.nanmean(tau_cos_intra)))
            buckets["Step rank order ||Delta Z|| (within tau_B)"].append(float(np.nanmean(tau_rank_intra)))
            buckets["Step-diff sign reversal"].append(float(np.mean(sign_rev)))

        for metric, vals in buckets.items():
            st = _mc_summary(np.array(vals))
            rows.append({"scenario": "Scenario 1 (Group G)", "condition": name, "metric": metric, **st})
    df = pd.DataFrame(rows)
    df.to_csv(OUT_RES / "scenario_01" / "scenario_01_geometric_invariance.csv", index=False)
    return df


# ---------------------------------------------------------------------------
# SCENARIO 2: Temporal gauge freedom in noisy discrete trajectories
# ---------------------------------------------------------------------------
def run_scenario_2() -> pd.DataFrame:
    n_p = 15
    conditions = [
        ("Affine h(s)=2s+1 (h''=0)", "affine"),
        ("Concave h(s)=log(1+2s) (h''<0)", "log"),
        ("Convex h(s)=0.5*s^2 (h''>0)", "quad"),
    ]
    rows = []
    for cell_id, (name_h, kind_h) in enumerate(conditions):
        err_discrete_ratio, accel_sign_rev, err_discrete_prod = [], [], []
        for r in range(N_REP):
            rng = _spawn_rng(2, cell_id, r)
            t = np.sort(rng.uniform(0.5, 10.0, size=n_p))
            a = rng.uniform(0.5, 1.5)
            b = rng.uniform(0.15, 0.35)
            # True latent scale s(t) = a*t + 0.5*b*t^2 with rate omega = a + b*t (acceleration +b > 0)
            s = a * t + 0.5 * b * (t**2)
            if kind_h == "affine":
                s_tilde = 2.0 * s + 1.0
            elif kind_h == "log":
                s_tilde = np.log(1.0 + 2.0 * s)
            else:
                s_tilde = 0.5 * (s**2)

            # Noisy 1D discrete trajectory Z(s) = 2.0*s + noise
            Z = 2.0 * s + rng.normal(0.0, 0.05, size=n_p)
            dt = np.diff(t)
            ds = np.diff(s)
            ds_tilde = np.diff(s_tilde)
            dZ = np.diff(Z)

            omega_hat = ds / dt
            omega_tilde_hat = ds_tilde / dt
            v_s_hat = dZ / ds
            v_s_tilde_hat = dZ / ds_tilde

            ratio_o = omega_hat[-1] / omega_hat[0]
            ratio_t = omega_tilde_hat[-1] / omega_tilde_hat[0]
            err_discrete_ratio.append(abs(ratio_t - ratio_o) / ratio_o)

            acel_o = np.diff(omega_hat)
            acel_t = np.diff(omega_tilde_hat)
            accel_sign_rev.append(float(np.mean(np.sign(acel_t) != np.sign(acel_o))))
            err_discrete_prod.append(float(np.max(np.abs((v_s_tilde_hat * omega_tilde_hat) - (v_s_hat * omega_hat)))))

        for metric, vals in [
            ("Relative error ratio omega_hat(t_n)/omega_hat(t_1)", err_discrete_ratio),
            ("Discrete acceleration sign reversal rate", accel_sign_rev),
            ("Max error discrete product v_s * omega", err_discrete_prod),
        ]:
            st = _mc_summary(np.array(vals))
            rows.append({"scenario": "Scenario 2 (Discrete gauge)", "condition": name_h, "metric": metric, **st})
    df = pd.DataFrame(rows)
    df.to_csv(OUT_RES / "scenario_02" / "scenario_02_gauge_reparameterization.csv", index=False)
    return df


# ---------------------------------------------------------------------------
# SCENARIO 3: Instrumental drift (anisotropic and orthogonal) vs. genuine change
# ---------------------------------------------------------------------------
def run_scenario_3() -> pd.DataFrame:
    d, K_A = 16, 15
    conditions = [
        ("No drift, static state", 0.0, 0.0, False),
        ("No drift, genuine change (specificity)", 0.0, 1.5, False),
        ("Orthogonal drift Q_w (inter-wave isometry)", 0.0, 0.0, True),
        ("Calibration drift delta=0.15", 0.15, 0.0, False),
        ("Calibration drift delta=0.40", 0.40, 0.0, False),
    ]
    rows = []
    for cell_id, (name, delta_drift, genuine_change, rot_ort) in enumerate(conditions):
        direct_disp, pair_taus, subj_disp = [], [], []
        for r in range(N_REP):
            rng = _spawn_rng(3, cell_id, r)
            A_ref = rng.normal(0.0, 1.0, size=(K_A, d))
            Z_t1 = rng.normal(0.0, 1.0, size=(1, d))
            Z_true_t2 = Z_t1 + (genuine_change / np.sqrt(d)) * rng.normal(0.0, 1.0, size=(1, d))
            if rot_ort:
                pert = random_orthogonal_matrix(d, rng)
            else:
                pert = np.eye(d) + delta_drift * rng.normal(0.0, 1.0 / np.sqrt(d), size=(d, d))
            A_wav = (pert @ A_ref.T).T
            Z_obs_t2 = (pert @ Z_true_t2.T).T

            aud = audit_anchors(A_ref, A_wav)
            direct_disp.append(aud["rel_direct_displacement"])
            pair_taus.append(aud["kendall_tau_pairs"])
            subj_disp.append(float(np.linalg.norm(Z_obs_t2 - Z_t1)))

        for metric, vals in [
            ("Direct anchor displacement", direct_disp),
            ("Pairwise anchor correlation tau_B", pair_taus),
            ("Observed displacement ||Z_2 - Z_1||", subj_disp),
        ]:
            st = _mc_summary(np.array(vals))
            rows.append({"scenario": "Scenario 3 (Drift vs. genuine change)", "condition": name, "metric": metric, **st})
    df = pd.DataFrame(rows)
    df.to_csv(OUT_RES / "scenario_03" / "scenario_03_anchor_drift.csv", index=False)
    return df


# ---------------------------------------------------------------------------
# SCENARIO 4: Statistical power in Q_pi for trajectories in R^d with irregular Delta t
# ---------------------------------------------------------------------------
def run_scenario_4() -> pd.DataFrame:
    d = 16
    ns = [5, 8, 12, 20, 50]
    effects = [("H0 (beta=0.0)", 0.0), ("H1 moderate (beta=0.4)", 0.4), ("H1 strong (beta=0.8)", 0.8)]
    rows = []
    cell_id = 0
    for n_p in ns:
        for name_eff, beta in effects:
            k_sp, k_cs = 0, 0
            for r in range(N_REP):
                rng = _spawn_rng(4, cell_id, r)
                dt = rng.uniform(1.0, 4.0, size=n_p - 1)
                t = np.concatenate([[0.0], np.cumsum(dt)])
                t_mid = 0.5 * (t[:-1] + t[1:])
                t_std = (t_mid - np.mean(t_mid)) / (np.std(t_mid) + 1e-12)
                # True trajectory in R^d whose speed scales as exp(beta * t_std)
                u_dir = rng.normal(0.0, 1.0, size=(n_p - 1, d))
                u_dir /= np.linalg.norm(u_dir, axis=1, keepdims=True)
                mean_step = dt * np.exp(beta * t_std)
                Z_true = np.vstack([np.zeros(d), np.cumsum(u_dir * mean_step[:, None], axis=0)])
                # Observational noise in Z (induces serial covariance in Delta Z)
                Z_obs = Z_true + rng.normal(0.0, 0.25 / np.sqrt(d), size=Z_true.shape)
                rhos = interval_speeds(Z_obs, t)

                # Estimator 1: Spearman on interval speeds rho_pi (n_p - 1 transitions)
                _, p_sp = spearmanr(t_mid, rhos)
                if not np.isnan(p_sp) and p_sp < 0.05:
                    k_sp += 1

                # Estimator 2: Cox-Stuart test on disjoint pairs (independent under H0)
                m_tr = len(rhos)
                half = m_tr // 2
                dif_disj = rhos[m_tr - half:] - rhos[:half]
                n_pos = int(np.sum(dif_disj > 0))
                p_cs = binomtest(n_pos, half, 0.5).pvalue if half > 0 else 1.0
                if p_cs < 0.05:
                    k_cs += 1

            for metric, k_rej in [
                ("Spearman on rho_pi (n_p-1)", k_sp),
                ("Cox-Stuart disjoint pairs (calibrated)", k_cs),
            ]:
                p_hat = k_rej / N_REP
                se = float(np.sqrt(p_hat * (1.0 - p_hat) / N_REP))
                w_lo, w_hi = _wilson_ci(k_rej, N_REP)
                rows.append({
                    "scenario": "Scenario 4 (Power in Q_pi)",
                    "n_p": n_p,
                    "transitions": n_p - 1,
                    "condition": name_eff,
                    "metric": metric,
                    "mean": p_hat,
                    "mc_se": se,
                    "wilson_ci_low": w_lo,
                    "wilson_ci_high": w_hi,
                })
            cell_id += 1
    df = pd.DataFrame(rows)
    df.to_csv(OUT_RES / "scenario_04" / "scenario_04_power_transitions.csv", index=False)
    return df


def main() -> None:
    t0 = time.perf_counter()
    df1 = run_scenario_1()
    print("Scenario 1 completed", flush=True)
    df2 = run_scenario_2()
    print("Scenario 2 completed", flush=True)
    df3 = run_scenario_3()
    print("Scenario 3 completed", flush=True)
    df4 = run_scenario_4()
    print("Scenario 4 completed", flush=True)
    elapsed = time.perf_counter() - t0

    summary = {
        "master_seed": MASTER_SEED,
        "replicates_per_cell": N_REP,
        "total_time_sec": round(elapsed, 3),
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "pandas": pd.__version__,
        },
        "total_nans": {
            "scenario_1": int(df1["n_nan"].sum()),
            "scenario_2": int(df2["n_nan"].sum()),
            "scenario_3": int(df3["n_nan"].sum()),
            "scenario_4": int(df4["mean"].isna().sum()),
        },
    }
    with open(OUT_RES / "ademp_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(f"ADEMP simulation completed in {elapsed:.2f} s. N_rep={N_REP} replicates per cell.")


if __name__ == "__main__":
    main()
