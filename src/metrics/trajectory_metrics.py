"""
trajectory_metrics.py
---------------------
Implementation of trajectory metrics in longitudinal embedding spaces,
admissible functionals under transformation groups G, the transition unit Q_pi,
and inter-wave instrumental invariance auditing via fixed anchors.

Intended exclusively for methodological demonstration and synthetic simulation
(ADEMP framework).
"""

from __future__ import annotations

import numpy as np
from scipy.spatial.distance import pdist
from scipy.stats import kendalltau, rankdata


def build_transitions(Z: np.ndarray, t_obs: np.ndarray) -> dict[str, np.ndarray]:
    """Construct the elementary analysis unit Q_pi = (Z_{i-1}, Z_i, Delta t, Delta Z).

    Parameters
    ----------
    Z : np.ndarray, shape (n_p, d)
        Sequence of latent representations for a participant.
    t_obs : np.ndarray, shape (n_p,)
        Strictly increasing observation timestamps.

    Returns
    -------
    dict with:
        'Z_prev': (n_p - 1, d) initial states of each transition
        'Z_curr': (n_p - 1, d) terminal states of each transition
        'delta_t': (n_p - 1,) observational time intervals
        'delta_Z': (n_p - 1, d) displacement vectors
        'step_norms': (n_p - 1,) Euclidean step norms ||Delta Z||_2
    """
    Z = np.asarray(Z, dtype=float)
    t_obs = np.asarray(t_obs, dtype=float)
    if Z.ndim != 2:
        raise ValueError("Z must be a 2D array with shape (n_p, d).")
    if t_obs.ndim != 1 or t_obs.shape[0] != Z.shape[0]:
        raise ValueError("t_obs must be 1D with the same length as Z.")
    if Z.shape[0] < 2:
        raise ValueError("At least n_p >= 2 observations are required to build transitions.")
    delta_t = np.diff(t_obs)
    if np.any(delta_t <= 0):
        raise ValueError("t_obs must be strictly increasing.")
    delta_Z = np.diff(Z, axis=0)
    step_norms = np.linalg.norm(delta_Z, axis=1)
    return {
        "Z_prev": Z[:-1],
        "Z_curr": Z[1:],
        "delta_t": delta_t,
        "delta_Z": delta_Z,
        "step_norms": step_norms,
    }


def normalize_l2_sphere(Z: np.ndarray, rtol: float = 1e-12) -> np.ndarray:
    """Project each row vector onto the unit hypersphere S^{d-1} in a scale-invariant manner."""
    Z = np.asarray(Z, dtype=float)
    norms = np.linalg.norm(Z, axis=1, keepdims=True)
    out = np.full_like(Z, np.nan, dtype=float)
    max_norm = float(np.max(norms)) if norms.size > 0 else 0.0
    if max_norm == 0.0 or not np.isfinite(max_norm):
        return out
    Z_scaled = Z / max_norm
    norms_scaled = np.linalg.norm(Z_scaled, axis=1, keepdims=True)
    valid = (norms_scaled > rtol)[:, 0]
    out[valid] = Z_scaled[valid] / norms_scaled[valid]
    return out


def total_path_length(Z: np.ndarray) -> float:
    """Total trajectory path length L = sum ||Delta Z_i||_2."""
    delta_Z = np.diff(np.asarray(Z, dtype=float), axis=0)
    return float(np.sum(np.linalg.norm(delta_Z, axis=1)))


def net_displacement(Z: np.ndarray) -> float:
    """Net displacement D = ||Z_n - Z_1||_2."""
    Z = np.asarray(Z, dtype=float)
    return float(np.linalg.norm(Z[-1] - Z[0]))


def bounded_straightness(Z: np.ndarray) -> float:
    """Bounded straightness index S_rect = D / L in [0, 1] using max-step scaling.

    Avoids the divergence of tortuosity R = L / D when D -> 0 in cyclic trajectories.
    """
    Z = np.asarray(Z, dtype=float)
    if Z.shape[0] < 2:
        return float("nan")
    deltas = np.diff(Z, axis=0)
    step_norms = np.linalg.norm(deltas, axis=1)
    a = float(np.max(step_norms))
    if a == 0.0 or not np.isfinite(a):
        return float("nan")
    deltas_scaled = deltas / a
    L_scaled = float(np.sum(np.linalg.norm(deltas_scaled, axis=1)))
    D_scaled = float(np.linalg.norm((Z[-1] - Z[0]) / a))
    return float(D_scaled / L_scaled)


def tortuosity(Z: np.ndarray) -> float:
    """Tortuosity R = L / D (NaN if D == 0 on the normalized scale)."""
    Z = np.asarray(Z, dtype=float)
    if Z.shape[0] < 2:
        return float("nan")
    deltas = np.diff(Z, axis=0)
    a = float(np.max(np.linalg.norm(deltas, axis=1)))
    if a == 0.0 or not np.isfinite(a):
        return float("nan")
    L_scaled = float(np.sum(np.linalg.norm(deltas / a, axis=1)))
    D_scaled = float(np.linalg.norm((Z[-1] - Z[0]) / a))
    if D_scaled <= 1e-12:
        return float("nan")
    return float(L_scaled / D_scaled)


def interval_speeds(Z: np.ndarray, t_obs: np.ndarray) -> np.ndarray:
    """Raw interval speeds rho_i = ||Delta Z_i||_2 / Delta t_i."""
    q = build_transitions(Z, t_obs)
    return q["step_norms"] / q["delta_t"]


def directional_cosines(Z: np.ndarray) -> np.ndarray:
    """Scale-invariant directional cosine between consecutive displacements (n_p - 2,).

    Explicitly excludes (NaN) intervals where ||Delta Z|| == 0.
    """
    delta_Z = np.diff(np.asarray(Z, dtype=float), axis=0)
    if delta_Z.shape[0] < 2:
        return np.array([], dtype=float)
    a = float(np.max(np.linalg.norm(delta_Z, axis=1)))
    if a == 0.0 or not np.isfinite(a):
        return np.full(delta_Z.shape[0] - 1, np.nan, dtype=float)
    d_scaled = delta_Z / a
    u = d_scaled[:-1]
    v = d_scaled[1:]
    nu = np.linalg.norm(u, axis=1)
    nv = np.linalg.norm(v, axis=1)
    denom = nu * nv
    cos = np.full(u.shape[0], np.nan, dtype=float)
    valid = denom > 1e-12
    cos[valid] = np.sum(u[valid] * v[valid], axis=1) / denom[valid]
    return cos


def step_rank_order(Z: np.ndarray) -> np.ndarray:
    """Within-trajectory rank order of ||Delta Z_i||_2 (1 .. n_p - 1)."""
    delta_Z = np.diff(np.asarray(Z, dtype=float), axis=0)
    step_norms = np.linalg.norm(delta_Z, axis=1)
    if np.unique(step_norms).size == step_norms.size:
        return np.argsort(np.argsort(step_norms)).astype(float) + 1.0
    return rankdata(step_norms, method="average")


def step_diff_signs(Z: np.ndarray, tol: float = 1e-12) -> np.ndarray:
    """Sign of the first difference of step lengths using a scale-relative tolerance."""
    delta_Z = np.diff(np.asarray(Z, dtype=float), axis=0)
    if delta_Z.shape[0] < 2:
        return np.empty(0, dtype=float)
    step_norms = np.linalg.norm(delta_Z, axis=1)
    a = float(np.max(step_norms))
    if a == 0.0 or not np.isfinite(a):
        return np.zeros(step_norms.shape[0] - 1, dtype=float)
    rel_diff = np.diff(step_norms / a)
    out = np.zeros_like(rel_diff)
    out[rel_diff > tol] = 1.0
    out[rel_diff < -tol] = -1.0
    return out


def angular_distance(u: np.ndarray, v: np.ndarray) -> float:
    """Angular geodesic distance d_ang(u, v) = arccos(<u_hat, v_hat>) in [0, pi]."""
    u = np.asarray(u, dtype=float)
    v = np.asarray(v, dtype=float)
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0 or not (np.isfinite(nu) and np.isfinite(nv)):
        return float("nan")
    cos_theta = float(np.dot(u / nu, v / nv))
    return float(np.arccos(np.clip(cos_theta, -1.0, 1.0)))


def geodesic_length(Z: np.ndarray) -> float:
    """Total geodesic path length L_ang on S^{d-1}."""
    U = normalize_l2_sphere(Z)
    if U.shape[0] < 2 or np.any(np.isnan(U)):
        return float("nan")
    cos_vals = np.sum(U[:-1] * U[1:], axis=1)
    angles = np.arccos(np.clip(cos_vals, -1.0, 1.0))
    return float(np.sum(angles))


def geodesic_displacement(Z: np.ndarray) -> float:
    """Net geodesic displacement D_ang = d_ang(U_1, U_n) on S^{d-1}."""
    U = normalize_l2_sphere(Z)
    if U.shape[0] < 2 or np.any(np.isnan(U)):
        return float("nan")
    return angular_distance(U[0], U[-1])


def geodesic_straightness(Z: np.ndarray) -> float:
    """Geodesic straightness S_ang = D_ang / L_ang on S^{d-1}."""
    L_ang = geodesic_length(Z)
    if not np.isfinite(L_ang) or L_ang == 0.0:
        return float("nan")
    D_ang = geodesic_displacement(Z)
    return float(D_ang / L_ang)


def local_step_ratio(Z: np.ndarray, idx_num: int, idx_den: int) -> float:
    """Local step-length ratio ||Delta Z_{idx_num}|| / ||Delta Z_{idx_den}||."""
    delta_Z = np.diff(np.asarray(Z, dtype=float), axis=0)
    step_norms = np.linalg.norm(delta_Z, axis=1)
    if step_norms[idx_den] <= 1e-12:
        return float("nan")
    return float(step_norms[idx_num] / step_norms[idx_den])


def audit_anchors(anchors_ref: np.ndarray, anchors_wave: np.ndarray) -> dict[str, float]:
    """Evaluate instrumental invariance using a fixed set of anchor texts A.

    Combines:
    1. Inter-wave direct displacement ||A_w - A_ref||_F / ||A_ref||_F
       (detects global translations and inter-wave orthogonal rotations).
    2. Kendall's tau_B rank correlation between intra-wave pairwise distances and
       relative Frobenius pairwise disparity (detects anisotropic deformations).
    """
    A_ref = np.asarray(anchors_ref, dtype=float)
    A_wav = np.asarray(anchors_wave, dtype=float)
    norm_A_ref = np.linalg.norm(A_ref, ord="fro")
    rel_direct_disp = (
        float(np.linalg.norm(A_wav - A_ref, ord="fro") / norm_A_ref)
        if norm_A_ref > 1e-12
        else float("nan")
    )
    d_ref = pdist(A_ref, metric="euclidean")
    d_wav = pdist(A_wav, metric="euclidean")
    tau, _ = kendalltau(d_ref, d_wav)
    norm_d_ref = np.linalg.norm(d_ref)
    rel_pair_disp = (
        float(np.linalg.norm(d_wav - d_ref) / norm_d_ref) if norm_d_ref > 1e-12 else float("nan")
    )
    return {
        "rel_direct_displacement": rel_direct_disp,
        "kendall_tau_pairs": float(tau),
        "rel_pairwise_disparity": rel_pair_disp,
    }


def random_orthogonal_matrix(d: int, rng: np.random.Generator) -> np.ndarray:
    """Generate a Haar-distributed orthogonal matrix Q in O(d)."""
    A = rng.standard_normal((d, d))
    Q, R = np.linalg.qr(A)
    signs = np.sign(np.diag(R))
    signs[signs == 0] = 1.0
    return Q * signs
