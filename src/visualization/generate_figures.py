# -*- coding: utf-8 -*-
"""
Reproducible figure generator (vector PDF + 300 DPI PNG)
for the English Behavior Research Methods methodological manuscript.

Reads exclusively verified simulation CSVs in `results/scenario_01..04/`
without altering any numerical data.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[2]
RES_DIR = BASE_DIR / "results"
OUT_PDF_DIR = BASE_DIR / "figures" / "simulation_results"
OUT_PNG_DIR = BASE_DIR / "figures" / "previews"
OUT_PDF_DIR.mkdir(parents=True, exist_ok=True)
OUT_PNG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.2,
    "axes.edgecolor": "#4f5d75",
    "axes.linewidth": 0.9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "grid.color": "#d8dee9",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "pdf.fonttype": 42,
})

PALETTE = {
    "ink": "#2d3142",
    "muted": "#4f5d75",
    "accent": "#bf4520",
    "link": "#2e5aa8",
    "series1": "#7c8f6f",
    "series2": "#5e7a9b",
    "series3": "#b8915a",
    "series5": "#6e6479",
}


def save_both(fig: plt.Figure, stem: str) -> None:
    pdf_path = OUT_PDF_DIR / f"{stem}.pdf"
    png_path = OUT_PNG_DIR / f"{stem}.png"
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight")
    fig.savefig(png_path, format="png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Generated: {pdf_path.name} and {png_path.name}")


def generate_fig1_gauge(df2: pd.DataFrame) -> None:
    """Scenario 2: Error comparison under temporal gauge reparameterizations."""
    cond_order = [
        "Affine h(s)=2s+1 (h''=0)",
        "Concave h(s)=log(1+2s) (h''<0)",
        "Convex h(s)=0.5*s^2 (h''>0)",
    ]
    labels = [
        "Affine\n(h'' = 0)",
        "Concave\n(log(1 + 2s))",
        "Convex\n(0.5 s^2)",
    ]
    piv_m = df2.pivot(index="condition", columns="metric", values="mean").reindex(cond_order)
    piv_se = df2.pivot(index="condition", columns="metric", values="mc_se").reindex(cond_order)

    err_ratio_raw = piv_m["Relative error ratio omega_hat(t_n)/omega_hat(t_1)"].values
    err_prod_raw = piv_m["Max error discrete product v_s * omega"].values
    inv_raw = piv_m["Discrete acceleration sign reversal rate"].values
    inv_se = piv_se["Discrete acceleration sign reversal rate"].values

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 4.1))
    x = np.arange(len(labels))
    w = 0.36

    b1 = ax1.bar(
        x - w / 2, np.maximum(err_ratio_raw, 1e-16), width=w, color=PALETTE["accent"],
        label="Velocity ratio omega_hat(t_n) / omega_hat(t_1)",
    )
    b2 = ax1.bar(
        x + w / 2, np.maximum(err_prod_raw, 1e-16), width=w, color=PALETTE["link"],
        label="Discrete product v_hat_s * omega_hat",
    )

    ax1.set_yscale("log")
    ax1.set_ylim(1e-17, 1e5)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("Mean relative error (log scale)")
    ax1.set_title("(A) Velocity ratio distortion vs. invariant product")
    ax1.grid(axis="y")
    ax1.legend(frameon=False, loc="upper left")

    for rect, val in zip(b1, err_ratio_raw):
        txt = f"{val:.2f}" if val >= 0.01 else f"{val:.1e}"
        ax1.text(
            rect.get_x() + rect.get_width() / 2, max(val, 1e-16) * 1.7, txt,
            ha="center", va="bottom", fontsize=7.5, color=PALETTE["ink"],
        )
    for rect, val in zip(b2, err_prod_raw):
        ax1.text(
            rect.get_x() + rect.get_width() / 2, max(val, 1e-16) * 1.7, f"{val:.1e}",
            ha="center", va="bottom", fontsize=7.5, color=PALETTE["ink"],
        )

    bars = ax2.bar(
        x, inv_raw, width=0.46, color=[PALETTE["series1"], PALETTE["accent"], PALETTE["series2"]],
        yerr=1.96 * inv_se, capsize=4, error_kw={"ecolor": PALETTE["ink"], "lw": 1.0},
    )
    ax2.set_ylim(0, 1.15)
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel("Sign reversal proportion (95% MC CI)")
    ax2.set_title("(B) Discrete acceleration sign reversals")
    ax2.grid(axis="y")
    for rect, val in zip(bars, inv_raw):
        ax2.text(
            rect.get_x() + rect.get_width() / 2, val + 0.04, f"{val:.3f}",
            ha="center", va="bottom", fontsize=8.0, fontweight="bold", color=PALETTE["ink"],
        )

    fig.tight_layout(w_pad=2.4)
    save_both(fig, "fig1_counterexample_and_gauge")


def generate_fig2_invariance_G(df1: pd.DataFrame) -> None:
    """Scenario 1: Heatmap of metric preservation under transformations."""
    pivot_mean = df1.pivot(index="condition", columns="metric", values="mean")
    pivot_mcse = df1.pivot(index="condition", columns="metric", values="mc_se")

    row_order = [
        "Orthogonal O(d)",
        "Global similarity cQ (c=2.5)",
        "Cohort similarity c_p Q",
        "Cohort similarity c_p Q + L2 Norm (S^{d-1})",
        "Anisotropic linear DQ (kappa=10)",
        "Pure diagonal G_diag (kappa=10)",
    ]
    row_labels = [
        "Orthogonal O(d)",
        "Global similarity cQ (c = 2.5)",
        "Cohort similarity c_p Q",
        "c_p Q + L2 norm. (S^{d-1})",
        "Anisotropic linear Lambda Q (kappa = 10)",
        "Pure diagonal G_diag (kappa = 10)",
    ]
    col_order = [
        "Length L (cohort tau_B)",
        "Displacement D (cohort tau_B)",
        "Straightness S=D/L (cohort tau_B)",
        "Mean speed rho_bar (cohort tau_B)",
        "Directional cosine (within tau_B)",
        "Step rank order ||Delta Z|| (within tau_B)",
        "Local ratio (cohort tau_B)",
        "Step-diff sign reversal",
    ]
    col_labels = ["L", "D", "S_rect", "Mean speed", "Cosine", "Step rank", "Local ratio", "Sign rev."]

    pivot_mean = pivot_mean.reindex(index=row_order, columns=col_order)
    pivot_mcse = pivot_mcse.reindex(index=row_order, columns=col_order)

    data = pivot_mean.values
    mcse = pivot_mcse.values

    fig, ax = plt.subplots(figsize=(10.4, 4.6))
    im = ax.imshow(data, cmap="YlGnBu", vmin=0.0, vmax=1.0, aspect="auto")

    ax.set_xticks(np.arange(len(col_labels)))
    ax.set_xticklabels(col_labels)
    ax.set_yticks(np.arange(len(row_labels)))
    ax.set_yticklabels(row_labels)
    ax.set_title("Ordinal agreement (tau_B) and step-difference sign reversals under G (N_rep = 200)", pad=12)

    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            val = data[i, j]
            se = mcse[i, j]
            if np.isnan(val):
                txt = "--"
                tc = PALETTE["muted"]
            else:
                txt = f"{val:.3f}\n({se:.3f})"
                tc = "white" if val >= 0.62 else PALETTE["ink"]
            ax.text(j, i, txt, ha="center", va="center", fontsize=7.5, color=tc, fontweight="medium")

    cbar = fig.colorbar(im, ax=ax, fraction=0.028, pad=0.025)
    cbar.set_label("Mean value (tau_B or reversal proportion)", fontsize=8.5)
    ax.axhline(3.5, color=PALETTE["accent"], linewidth=1.8, linestyle="--")
    fig.tight_layout()
    save_both(fig, "fig2_invariance_G")


def generate_fig3_drift(df3: pd.DataFrame) -> None:
    """Scenario 3: Separation between anchor drift and genuine longitudinal change."""
    cond_order = [
        "No drift, static state",
        "No drift, genuine change (specificity)",
        "Orthogonal drift Q_w (inter-wave isometry)",
        "Calibration drift delta=0.15",
        "Calibration drift delta=0.40",
    ]
    labels = [
        "No drift\nstatic",
        "No drift\ngenuine change",
        "Orthogonal\ndrift Q_w",
        "Drift\ndelta = 0.15",
        "Drift\ndelta = 0.40",
    ]
    piv_m = df3.pivot(index="condition", columns="metric", values="mean").reindex(cond_order)
    piv_se = df3.pivot(index="condition", columns="metric", values="mc_se").reindex(cond_order)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 4.3))
    x = np.arange(len(labels))
    w = 0.36

    ax1.bar(
        x - w / 2, piv_m["Observed displacement ||Z_2 - Z_1||"], width=w,
        yerr=1.96 * piv_se["Observed displacement ||Z_2 - Z_1||"], capsize=3.5,
        color=PALETTE["link"], label="Trajectory displacement ||Z_2 - Z_1||",
        error_kw={"ecolor": PALETTE["ink"], "lw": 0.9},
    )
    ax1.bar(
        x + w / 2, piv_m["Direct anchor displacement"], width=w,
        yerr=1.96 * piv_se["Direct anchor displacement"], capsize=3.5,
        color=PALETTE["accent"], label="Direct anchor displacement",
        error_kw={"ecolor": PALETTE["ink"], "lw": 0.9},
    )
    ax1.set_ylim(0, 6.9)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    ax1.set_ylabel("L2 magnitude (95% MC CI)")
    ax1.set_title("(A) Trajectory vs. direct anchor displacement")
    ax1.grid(axis="y")
    ax1.legend(frameon=False, loc="upper left")

    bars = ax2.bar(
        x, piv_m["Pairwise anchor correlation tau_B"], width=0.50,
        yerr=1.96 * piv_se["Pairwise anchor correlation tau_B"], capsize=3.5,
        color=PALETTE["series1"], error_kw={"ecolor": PALETTE["ink"], "lw": 0.9},
    )
    ax2.set_ylim(0, 1.14)
    ax2.set_xticks(x)
    ax2.set_xticklabels(labels)
    ax2.set_ylabel("Pairwise anchor ordinal agreement (tau_B)")
    ax2.set_title("(B) Pairwise anchor ordinal agreement")
    ax2.grid(axis="y")
    for rect, val in zip(bars, piv_m["Pairwise anchor correlation tau_B"]):
        ax2.text(
            rect.get_x() + rect.get_width() / 2, val + 0.03, f"{val:.3f}",
            ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=PALETTE["ink"],
        )

    fig.tight_layout(w_pad=3.0)
    save_both(fig, "fig3_anchor_drift")


def generate_fig4_power(df4: pd.DataFrame) -> None:
    """Scenario 4: Power and Type I error curves with 95% Wilson CIs."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.0, 4.3), sharey=True)

    styles = [
        ("Spearman on rho_pi (n_p-1)", "Spearman rho", PALETTE["link"], "o", "-"),
        ("Cox-Stuart disjoint pairs (calibrated)", "Cox-Stuart", PALETTE["accent"], "s", "--"),
    ]

    sub_h0 = df4[df4["condition"] == "H0 (beta=0.0)"]
    for metric, label, color, marker, ls in styles:
        d = sub_h0[sub_h0["metric"] == metric].sort_values("n_p")
        x = d["n_p"].values
        y = d["mean"].values
        yerr_low = np.maximum(0.0, y - d["wilson_ci_low"].values)
        yerr_high = np.maximum(0.0, d["wilson_ci_high"].values - y)
        ax1.errorbar(
            x, y, yerr=[yerr_low, yerr_high],
            color=color, marker=marker, linestyle=ls, linewidth=1.8, markersize=5.5,
            capsize=3.5, label=label,
        )
    ax1.axhline(0.05, color=PALETTE["muted"], linestyle=":", linewidth=1.2, label="Nominal alpha = 0.05")
    ax1.set_xscale("log")
    ax1.set_xticks([5, 8, 12, 20, 50])
    ax1.get_xaxis().set_major_formatter(plt.ScalarFormatter())
    ax1.minorticks_off()
    ax1.set_xlabel("Time points per participant (n_p)")
    ax1.set_ylabel("Rejection rate (95% Wilson CI)")
    ax1.set_ylim(-0.04, 1.08)
    ax1.set_title("(A) Null regime H0 (beta = 0.0)")
    ax1.grid(True, which="major")
    ax1.legend(frameon=False, loc="upper right")

    for cond, suffix, alpha_line in [
        ("H1 moderate (beta=0.4)", " (beta = 0.4)", 1.0),
        ("H1 strong (beta=0.8)", " (beta = 0.8)", 0.55),
    ]:
        sub_h1 = df4[df4["condition"] == cond]
        for metric, label, color, marker, ls in styles:
            d = sub_h1[sub_h1["metric"] == metric].sort_values("n_p")
            x = d["n_p"].values
            y = d["mean"].values
            yerr_low = np.maximum(0.0, y - d["wilson_ci_low"].values)
            yerr_high = np.maximum(0.0, d["wilson_ci_high"].values - y)
            ax2.errorbar(
                x, y, yerr=[yerr_low, yerr_high],
                color=color, marker=marker, linestyle=ls if alpha_line == 1.0 else ":",
                linewidth=1.8, markersize=5.0, alpha=alpha_line,
                capsize=3.5, label=f"{label}{suffix}",
            )
    ax2.axhline(0.80, color=PALETTE["series1"], linestyle=":", linewidth=1.2, label="Target power = 0.80")
    ax2.set_xscale("log")
    ax2.set_xticks([5, 8, 12, 20, 50])
    ax2.get_xaxis().set_major_formatter(plt.ScalarFormatter())
    ax2.minorticks_off()
    ax2.set_xlabel("Time points per participant (n_p)")
    ax2.set_title("(B) Statistical power under H1 (beta = 0.4 and 0.8)")
    ax2.grid(True, which="major")
    ax2.legend(frameon=False, loc="lower right", ncol=1)

    fig.tight_layout(w_pad=2.0)
    save_both(fig, "fig4_transition_power")


def main() -> None:
    df1 = pd.read_csv(RES_DIR / "scenario_01" / "scenario_01_geometric_invariance.csv")
    df2 = pd.read_csv(RES_DIR / "scenario_02" / "scenario_02_gauge_reparameterization.csv")
    df3 = pd.read_csv(RES_DIR / "scenario_03" / "scenario_03_anchor_drift.csv")
    df4 = pd.read_csv(RES_DIR / "scenario_04" / "scenario_04_power_transitions.csv")

    generate_fig1_gauge(df2)
    generate_fig2_invariance_G(df1)
    generate_fig3_drift(df3)
    generate_fig4_power(df4)


if __name__ == "__main__":
    main()
