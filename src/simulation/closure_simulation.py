"""
closure_simulation.py
---------------------
Final ADEMP closure simulations for the *Tres tiempos* methodological study:
1. Final Scenario 3 (results/scenario_03_closure/):
   - N_cal = 5000 independent null replicates and N_val = 2000 independent
     validation replicates per condition (d = 16).
   - Sensitivity of the H0-calibrated rule across three baseline noise levels:
     sigma_null in {1e-5, 1e-4, 1e-3}.
   - Full spectral diagnostics for K_A = 20 (centered rank, sigma_max, sigma_min,
     kappa_2 with median, IQR, and p5-p95) and false-positive rates for K_A = 15
     and K_A = 20.
2. Final Scenario 4 (results/scenario_04_closure/):
   - N_cal = 5000 independent null replicates (seed tag 4300 + n_p) and
     N_val = 2000 independent validation replicates per cell (seed tag 4400 + cond_idx).
   - Full grid: n_p in {5, 8, 12, 20, 50}, beta in {0.0, 0.4, 0.8}, d = 16,
     for independent_increments and observational_noise separately.
   - Rank-based Monte Carlo p-values against null statistics with tie handling
     (strict >= and mid-p) for both Spearman and Cox-Stuart.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "src" / "metrics"))

from trajectory_metrics import audit_anchors, random_orthogonal_matrix  # noqa: E402

MASTER_SEED = 20261206


def _rng(tag: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([MASTER_SEED, tag]))


def _wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float, float, float]:
    p = k / n
    mcse = math.sqrt(p * (1.0 - p) / n)
    denom = 1.0 + (z * z) / n
    center = (p + (z * z) / (2.0 * n)) / denom
    radius = z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n) / denom
    return p, mcse, max(0.0, center - radius), min(1.0, center + radius)


def _unit_orthogonal_vector(A: np.ndarray) -> np.ndarray:
    _, _, vt = np.linalg.svd(A, full_matrices=True)
    v = vt[-1]
    return v / np.linalg.norm(v)


def run_anchors_closure(out_dir: Path, n_cal: int = 5000, n_val: int = 2000) -> dict:
    """N_cal=5000 calibration and N_val=2000 validation with sigma_null sensitivity."""
    out_dir.mkdir(parents=True, exist_ok=True)
    d = 16
    sigmas = [1e-5, 1e-4, 1e-3]

    # Independent calibration per baseline noise level
    thresholds = {}
    for idx_s, sigma_null in enumerate(sigmas):
        rng_cal = _rng(3300 + idx_s)
        d15 = np.empty(n_cal, dtype=float)
        d20 = np.empty(n_cal, dtype=float)
        for r in range(n_cal):
            A15 = rng_cal.normal(0.0, 1.0, size=(15, d))
            E15 = rng_cal.normal(0.0, sigma_null, size=(15, d))
            d15[r] = float(np.linalg.norm(E15) / np.linalg.norm(A15))

            A20 = rng_cal.normal(0.0, 1.0, size=(20, d))
            E20 = rng_cal.normal(0.0, sigma_null, size=(20, d))
            d20[r] = float(np.linalg.norm(E20) / np.linalg.norm(A20))
        thresholds[str(sigma_null)] = {
            "tau_15": float(np.quantile(d15, 0.99)),
            "tau_20": float(np.quantile(d20, 0.99)),
        }

    # Independent validation (N_val = 2000)
    rng_val = _rng(3400)
    summary_rows = []
    ranks_20 = np.empty(n_val, dtype=int)
    smax_20 = np.empty(n_val, dtype=float)
    smin_20 = np.empty(n_val, dtype=float)
    kappa_20 = np.empty(n_val, dtype=float)

    # Pre-generate 2000 validation geometric configurations for uniform sensitivity evaluation
    deltas_val = {
        (15, "Q_adversarial"): np.empty(n_val, dtype=float),
        (20, "Q_adversarial"): np.empty(n_val, dtype=float),
        (20, "Rotation_O16"): np.empty(n_val, dtype=float),
        (20, "Similarity_1.5Q"): np.empty(n_val, dtype=float),
    }
    tau_b_adv15 = np.empty(n_val, dtype=float)
    err_traj_15 = np.empty(n_val, dtype=float)
    norm_a15 = np.empty(n_val, dtype=float)
    norm_a20 = np.empty(n_val, dtype=float)

    for rep in range(n_val):
        A15 = rng_val.normal(0.0, 1.0, size=(15, d))
        norm_a15[rep] = float(np.linalg.norm(A15))
        v = _unit_orthogonal_vector(A15)
        Q_adv = np.eye(d) - 2.0 * np.outer(v, v)
        aud_15_adv = audit_anchors(A15, (Q_adv @ A15.T).T)
        deltas_val[(15, "Q_adversarial")][rep] = aud_15_adv["rel_direct_displacement"]
        tau_b_adv15[rep] = aud_15_adv["kendall_tau_pairs"]
        Z_v = np.outer(np.linspace(1.0, 5.0, 8), v)
        err_traj_15[rep] = float(np.linalg.norm((Q_adv @ Z_v.T).T - Z_v) / np.linalg.norm(Z_v))

        A20 = rng_val.normal(0.0, 1.0, size=(20, d))
        norm_a20[rep] = float(np.linalg.norm(A20))
        A20_cent = A20 - A20.mean(axis=0, keepdims=True)
        ranks_20[rep] = int(np.linalg.matrix_rank(A20_cent))
        sv = np.linalg.svd(A20_cent, compute_uv=False)
        smax_20[rep] = float(sv[0])
        smin_20[rep] = float(sv[d - 1])
        kappa_20[rep] = float(sv[0] / sv[d - 1])

        deltas_val[(20, "Q_adversarial")][rep] = audit_anchors(A20, (Q_adv @ A20.T).T)["rel_direct_displacement"]
        Q_gen = random_orthogonal_matrix(d, rng_val)
        deltas_val[(20, "Rotation_O16")][rep] = audit_anchors(A20, (Q_gen @ A20.T).T)["rel_direct_displacement"]
        deltas_val[(20, "Similarity_1.5Q")][rep] = audit_anchors(A20, 1.5 * (Q_gen @ A20.T).T)["rel_direct_displacement"]

    for idx_s, sigma_null in enumerate(sigmas):
        rng_h0 = _rng(3500 + idx_s)
        tau_15 = thresholds[str(sigma_null)]["tau_15"]
        tau_20 = thresholds[str(sigma_null)]["tau_20"]

        d15_h0 = np.array([float(np.linalg.norm(rng_h0.normal(0.0, sigma_null, size=(15, d))) / norm_a15[r]) for r in range(n_val)])
        d20_h0 = np.array([float(np.linalg.norm(rng_h0.normal(0.0, sigma_null, size=(20, d))) / norm_a20[r]) for r in range(n_val)])

        for ka, cond, arr, tau in [
            (15, "H0_no_drift", d15_h0, tau_15),
            (15, "Q_adversarial", deltas_val[(15, "Q_adversarial")], tau_15),
            (20, "H0_no_drift", d20_h0, tau_20),
            (20, "Q_adversarial", deltas_val[(20, "Q_adversarial")], tau_20),
            (20, "Rotation_O16", deltas_val[(20, "Rotation_O16")], tau_20),
            (20, "Similarity_1.5Q", deltas_val[(20, "Similarity_1.5Q")], tau_20),
        ]:
            k_det = int(np.sum(arr > tau))
            p_det, mcse, ci_l, ci_u = _wilson_ci(k_det, n_val)
            summary_rows.append({
                "sigma_null": sigma_null,
                "threshold_tau": tau,
                "K_A": ka,
                "condition": cond,
                "n_cal": n_cal,
                "n_val": n_val,
                "detections": k_det,
                "detection_rate": p_det,
                "mcse": mcse,
                "wilson_low": ci_l,
                "wilson_high": ci_u,
                "delta_A_median": float(np.median(arr)),
                "delta_A_p05": float(np.quantile(arr, 0.05)),
                "delta_A_p95": float(np.quantile(arr, 0.95)),
            })

    df_res = pd.DataFrame(summary_rows)
    df_res.to_csv(out_dir / "scenario_03_anchors_closure.csv", index=False)

    df_spec = pd.DataFrame({
        "rep": np.arange(n_val),
        "centered_rank_20": ranks_20,
        "sigma_max_20": smax_20,
        "sigma_min_20": smin_20,
        "kappa_2_20": kappa_20,
    })
    df_spec.to_csv(out_dir / "scenario_03_spectral_K20.csv", index=False)

    return {
        "d": d,
        "n_cal": n_cal,
        "n_val": n_val,
        "sensitivity_sigmas": sigmas,
        "thresholds": thresholds,
        "K_A_20_spectral": {
            "rank_min": int(np.min(ranks_20)),
            "rank_max": int(np.max(ranks_20)),
            "full_rank_prop": float(np.mean(ranks_20 == d)),
            "sigma_max_median": float(np.median(smax_20)),
            "sigma_max_iqr": [float(np.quantile(smax_20, 0.25)), float(np.quantile(smax_20, 0.75))],
            "sigma_min_median": float(np.median(smin_20)),
            "sigma_min_iqr": [float(np.quantile(smin_20, 0.25)), float(np.quantile(smin_20, 0.75))],
            "kappa_2_median": float(np.median(kappa_20)),
            "kappa_2_iqr": [float(np.quantile(kappa_20, 0.25)), float(np.quantile(kappa_20, 0.75))],
            "kappa_2_p05_p95": [float(np.quantile(kappa_20, 0.05)), float(np.quantile(kappa_20, 0.95))],
        },
        "K_A_15_adversarial_tau_B_median": float(np.median(tau_b_adv15)),
        "K_A_15_orthogonal_trajectory_change_min": float(np.min(err_traj_15)),
        "summary": summary_rows,
    }


def _spearman_vec(v: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    from scipy.stats import t as t_dist

    n_rep, m = v.shape
    x_rank = np.arange(1, m + 1, dtype=float)
    x_cent = x_rank - x_rank.mean()
    order = np.argsort(v, axis=1)
    y_rank = np.empty_like(v)
    rows = np.arange(n_rep)[:, None]
    y_rank[rows, order] = np.arange(1, m + 1, dtype=float)
    y_cent = y_rank - y_rank.mean(axis=1, keepdims=True)
    num = np.sum(y_cent * x_cent[None, :], axis=1)
    den = np.sqrt(np.sum(y_cent ** 2, axis=1) * np.sum(x_cent ** 2))
    rs = np.divide(num, den, out=np.zeros(n_rep), where=den > 0)
    rs_clip = np.clip(rs, -1.0 + 1e-15, 1.0 - 1e-15)
    t_stat = rs_clip * np.sqrt((m - 2.0) / (1.0 - rs_clip ** 2))
    p_vals = 2.0 * t_dist.sf(np.abs(t_stat), df=m - 2)
    p_vals = np.where(np.abs(rs) >= 1.0 - 1e-15, 0.0, p_vals)
    return rs, p_vals


def _cox_stuart_vec(v: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    from scipy.stats import binomtest

    n_rep, m_len = v.shape
    k_pairs = m_len // 2
    dif = v[:, m_len - k_pairs :] - v[:, :k_pairs]
    k_pos = np.sum(dif > 0.0, axis=1)
    n_eff = np.sum(dif != 0.0, axis=1)
    cache: dict[tuple[int, int], float] = {}
    p_vals = np.ones(n_rep, dtype=float)
    for i in range(n_rep):
        key = (int(k_pos[i]), int(n_eff[i]))
        if key[1] == 0:
            p_vals[i] = 1.0
        else:
            if key not in cache:
                cache[key] = float(binomtest(key[0], key[1], 0.5, alternative="two-sided").pvalue)
            p_vals[i] = cache[key]
    stat = np.abs(k_pos - 0.5 * n_eff)
    return stat, p_vals


def _mc_pvalues_with_ties(null_stats: np.ndarray, obs_stats: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute two-sided MC p-values (strict >= and mid-p for ties)."""
    n_cal = len(null_stats)
    s_null = np.sort(null_stats)
    idx_left = np.searchsorted(s_null, obs_stats, side="left")
    idx_right = np.searchsorted(s_null, obs_stats, side="right")
    n_gt = n_cal - idx_right
    n_eq = idx_right - idx_left
    p_strict = (n_gt + n_eq + 1.0) / (n_cal + 1.0)
    p_mid = (n_gt + 0.5 * n_eq + 0.5) / (n_cal + 1.0)
    return p_strict, p_mid


def _generate_speeds(
    rng: np.random.Generator, n_rep: int, n_points: int, d: int, regime: str, beta: float
) -> tuple[np.ndarray, float]:
    dt = np.ones(n_points - 1, dtype=float)
    t_mid = np.arange(n_points - 1, dtype=float)
    t_std = (t_mid - t_mid.mean()) / (t_mid.std() if t_mid.std() > 0 else 1.0)
    scale_beta = np.exp(beta * t_std)

    if regime == "independent_increments":
        steps = rng.normal(0.0, 1.0, size=(n_rep, n_points - 1, d)) * scale_beta[None, :, None]
        v = np.linalg.norm(steps, axis=2) / dt[None, :]
    elif regime == "observational_noise":
        rho_0 = 2.5 if beta > 0.0 else 0.0
        X = np.zeros((n_rep, n_points, d), dtype=float)
        if rho_0 > 0.0:
            X[:, 1:, 0] = np.cumsum(rho_0 * scale_beta)[None, :]
        Z = X + rng.normal(0.0, 1.0, size=(n_rep, n_points, d))
        v = np.linalg.norm(np.diff(Z, axis=1), axis=2) / dt[None, :]
    else:
        raise ValueError(f"Unknown regime: {regime}")

    if v.shape[1] >= 2:
        c1_list = [np.corrcoef(v[i, :-1], v[i, 1:])[0, 1] for i in range(min(n_rep, 500))]
        c1_mean = float(np.nanmean(c1_list))
    else:
        c1_mean = 0.0
    return v, c1_mean


def run_serial_closure(out_dir: Path, n_cal: int = 5000, n_val: int = 2000) -> dict:
    """Full evaluation with rank-based MC p-values, ties, and split calibration/validation."""
    out_dir.mkdir(parents=True, exist_ok=True)
    d = 16
    alpha = 0.05
    np_grid = [5, 8, 12, 20, 50]
    betas = [0.0, 0.4, 0.8]
    regimes = ["independent_increments", "observational_noise"]

    # Phase 1: Reference null distributions under observational noise (N_cal = 5000)
    calibration = {}
    null_spearman = {}
    null_cs = {}
    for n_p in np_grid:
        rng_cal = _rng(4300 + n_p)
        v_cal, _ = _generate_speeds(rng_cal, n_cal, n_p, d, "observational_noise", beta=0.0)
        rs_cal, _ = _spearman_vec(v_cal)
        cs_cal, _ = _cox_stuart_vec(v_cal)
        abs_rs = np.abs(rs_cal)
        null_spearman[n_p] = abs_rs
        null_cs[n_p] = cs_cal
        calibration[n_p] = {
            "spearman_q95": float(np.quantile(abs_rs, 0.95)),
            "spearman_p99": float(np.quantile(abs_rs, 0.99)),
            "cs_q95": float(np.quantile(cs_cal, 0.95)),
            "cs_max_theoretical": float((n_p - 1) // 2 / 2.0),
        }

    # Phase 2: Independent evaluation (N_val = 2000 per cell)
    rows = []
    cond_idx = 0
    for n_p in np_grid:
        for reg in regimes:
            for beta in betas:
                cond_idx += 1
                rng_val = _rng(4400 + cond_idx)
                v_val, c1_mean = _generate_speeds(rng_val, n_val, n_p, d, reg, beta)
                rs_val, p_sp_asymp = _spearman_vec(v_val)
                cs_val, p_cs_exact = _cox_stuart_vec(v_val)

                p_sp_mc_str, p_sp_mc_mid = _mc_pvalues_with_ties(null_spearman[n_p], np.abs(rs_val))
                p_cs_mc_str, p_cs_mc_mid = _mc_pvalues_with_ties(null_cs[n_p], cs_val)

                methods = [
                    ("Spearman_asymptotic", int(np.sum(p_sp_asymp < alpha))),
                    ("Spearman_MC_strict", int(np.sum(p_sp_mc_str <= alpha))),
                    ("Spearman_MC_midp", int(np.sum(p_sp_mc_mid <= alpha))),
                    ("CoxStuart_exact", int(np.sum(p_cs_exact < alpha))),
                    ("CoxStuart_MC_strict", int(np.sum(p_cs_mc_str <= alpha))),
                    ("CoxStuart_MC_midp", int(np.sum(p_cs_mc_mid <= alpha))),
                ]
                for method, k in methods:
                    p_hat, mcse, ci_l, ci_u = _wilson_ci(k, n_val)
                    rows.append({
                        "n_p": n_p,
                        "d": d,
                        "regime": reg,
                        "beta": beta,
                        "method": method,
                        "n_cal": n_cal,
                        "n_val": n_val,
                        "rejections": k,
                        "rejection_rate": p_hat,
                        "mcse": mcse,
                        "wilson_low": ci_l,
                        "wilson_high": ci_u,
                        "mean_serial_corr_lag1": c1_mean,
                    })

    df = pd.DataFrame(rows)
    df.to_csv(out_dir / "scenario_04_calibration_closure.csv", index=False)

    return {
        "d": d,
        "alpha": alpha,
        "n_cal": n_cal,
        "n_val": n_val,
        "np_grid": np_grid,
        "calibration": calibration,
        "full_table": rows,
    }


def generate_closure_figures(fig_dir: Path, res3: dict, res4: dict) -> None:
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.size": 9.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    })

    # Scenario 3 figure: baseline noise sensitivity and K_A=15 vs K_A=20 detection
    df3 = pd.DataFrame(res3["summary"])
    sub_s1e4 = df3[df3["sigma_null"] == 1e-4]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))

    labels = ["K_A=15\n(H0)", "K_A=15\n(Q_adv)", "K_A=20\n(H0)", "K_A=20\n(Q_adv)", "K_A=20\n(O(16))", "K_A=20\n(1.5Q)"]
    keys = [(15, "H0_no_drift"), (15, "Q_adversarial"), (20, "H0_no_drift"), (20, "Q_adversarial"), (20, "Rotation_O16"), (20, "Similarity_1.5Q")]
    rates = [float(sub_s1e4[(sub_s1e4["K_A"] == k) & (sub_s1e4["condition"] == c)]["detection_rate"].iloc[0]) for k, c in keys]
    cols = ["#5a6580", "#bf4520", "#4f5d75", "#2e5aa8", "#5e7a9b", "#7c8f6f"]
    bars = ax1.bar(labels, rates, color=cols, width=0.58)
    ax1.axhline(0.01, color="#bf4520", linestyle="--", linewidth=1.0, label="Nominal null rate (1%)")
    ax1.set_ylabel("Detection rate (N_val = 2000)")
    ax1.set_title(r"(A) Detection with calibrated rule ($\sigma_{\mathrm{null}}=10^{-4}$)")
    ax1.set_ylim(0, 1.18)
    ax1.tick_params(axis="x", labelsize=7.5)
    ax1.legend(frameon=False, fontsize=7.5, loc="upper left")
    for b, v in zip(bars, rates):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=7.5)

    sig_labels = [r"$10^{-5}$", r"$10^{-4}$", r"$10^{-3}$"]
    x = np.arange(3)
    w = 0.32
    fp15 = [float(df3[(df3["sigma_null"] == s) & (df3["K_A"] == 15) & (df3["condition"] == "H0_no_drift")]["detection_rate"].iloc[0]) for s in res3["sensitivity_sigmas"]]
    fp20 = [float(df3[(df3["sigma_null"] == s) & (df3["K_A"] == 20) & (df3["condition"] == "H0_no_drift")]["detection_rate"].iloc[0]) for s in res3["sensitivity_sigmas"]]
    ax2.bar(x - w / 2, fp15, width=w, label="K_A = 15 (H0)", color="#b8915a")
    ax2.bar(x + w / 2, fp20, width=w, label="K_A = 20 (H0)", color="#2e5aa8")
    ax2.axhline(0.01, color="#bf4520", linestyle="--", linewidth=1.0, label="Nominal 0.01")
    ax2.set_xticks(x)
    ax2.set_xticklabels(sig_labels)
    ax2.set_xlabel(r"Baseline noise level $\sigma_{\mathrm{null}}$")
    ax2.set_ylabel("False-positive rate (N_val = 2000)")
    ax2.set_title("(B) False-positive stability under $H_0$")
    ax2.set_ylim(0, 0.03)
    ax2.legend(frameon=False, fontsize=7.5)

    fig.tight_layout()
    fig.savefig(fig_dir / "fig_scenario3_anchor_rank.pdf", bbox_inches="tight")
    fig.savefig(fig_dir / "fig_scenario3_anchor_rank.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # Scenario 4 figure: H0 and H1 (beta=0.8) under observational noise
    df4 = pd.DataFrame(res4["full_table"])
    np_vals = res4["np_grid"]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 4.1))

    for method, label, col, ls, mk in [
        ("Spearman_asymptotic", "Asymptotic Spearman", "#4f5d75", "--", "o"),
        ("Spearman_MC_strict", "MC Spearman (strict)", "#7c8f6f", "-", "s"),
        ("CoxStuart_exact", "Exact Cox-Stuart", "#b8915a", ":", "^"),
        ("CoxStuart_MC_strict", "MC Cox-Stuart (strict)", "#6e6479", "-.", "D"),
    ]:
        s_h0 = df4[(df4["beta"] == 0.0) & (df4["regime"] == "observational_noise") & (df4["method"] == method)].sort_values("n_p")
        ax1.plot(s_h0["n_p"], s_h0["rejection_rate"], marker=mk, linestyle=ls, color=col, label=label)
        s_h1 = df4[(df4["beta"] == 0.8) & (df4["regime"] == "observational_noise") & (df4["method"] == method)].sort_values("n_p")
        ax2.plot(s_h1["n_p"], s_h1["rejection_rate"], marker=mk, linestyle=ls, color=col, label=label)

    ax1.axhline(0.05, color="#bf4520", linestyle="--", linewidth=1.0, label="Nominal alpha = 0.05")
    ax1.set_xticks(np_vals)
    ax1.set_xlabel(r"Number of observations $n_p$")
    ax1.set_ylabel("Type I error rate (N_val = 2000)")
    ax1.set_title(r"(A) $H_0$ under observational noise ($d=16$)")
    ax1.set_ylim(-0.005, 0.145)

    ax2.set_xticks(np_vals)
    ax2.set_xlabel(r"Number of observations $n_p$")
    ax2.set_ylabel("Statistical power (N_val = 2000)")
    ax2.set_title(r"(B) $H_1$ ($\beta=0.8$) under observational noise ($d=16$)")
    ax2.set_ylim(-0.03, 1.08)

    handles, labels_leg = ax1.get_legend_handles_labels()
    fig.legend(handles, labels_leg, loc="upper center", bbox_to_anchor=(0.5, 1.03), ncol=5, frameon=False, fontsize=7.8)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(fig_dir / "fig_scenario4_serial_calibration.pdf", bbox_inches="tight")
    fig.savefig(fig_dir / "fig_scenario4_serial_calibration.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    res3 = run_anchors_closure(REPO_ROOT / "results" / "scenario_03_closure", n_cal=5000, n_val=2000)
    res4 = run_serial_closure(REPO_ROOT / "results" / "scenario_04_closure", n_cal=5000, n_val=2000)
    generate_closure_figures(REPO_ROOT / "figures" / "simulation_results", res3, res4)

    summary = {
        "master_seed": MASTER_SEED,
        "scenario_3_closure": res3,
        "scenario_4_closure": {
            "d": res4["d"],
            "alpha": res4["alpha"],
            "n_cal": res4["n_cal"],
            "n_val": res4["n_val"],
            "np_grid": res4["np_grid"],
            "calibration": res4["calibration"],
        },
    }
    out_json = REPO_ROOT / "results" / "closure_summary.json"
    out_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print("CLOSURE_SIMULATION_COMPLETED")


if __name__ == "__main__":
    main()
