"""
test_metrics_and_simulation.py
------------------------------
Automated unit tests verifying mathematical invariance, equivariance,
counterexamples, gauge freedom, extreme scale stability, geodesic vs. chord
relations, discrete telescoping identity, and inter-wave anchor auditing.
"""

import sys
import unittest
from pathlib import Path

import numpy as np

METRICS_DIR = Path(__file__).resolve().parents[2] / "src" / "metrics"
sys.path.insert(0, str(METRICS_DIR))

from trajectory_metrics import (
    audit_anchors,
    bounded_straightness,
    build_transitions,
    directional_cosines,
    geodesic_displacement,
    geodesic_length,
    geodesic_straightness,
    interval_speeds,
    local_step_ratio,
    net_displacement,
    normalize_l2_sphere,
    random_orthogonal_matrix,
    step_diff_signs,
    step_rank_order,
    tortuosity,
    total_path_length,
    angular_distance,
)


class TestMathematicalProperties(unittest.TestCase):
    def setUp(self) -> None:
        self.rng = np.random.default_rng(42)
        self.Z = np.cumsum(self.rng.normal(0, 1, size=(12, 8)), axis=0)
        self.t = np.cumsum(self.rng.uniform(1.0, 4.0, size=12))

    def test_exact_orthogonal_invariance(self) -> None:
        Q = random_orthogonal_matrix(8, self.rng)
        ZQ = (Q @ self.Z.T).T
        self.assertAlmostEqual(total_path_length(self.Z), total_path_length(ZQ), places=10)
        self.assertAlmostEqual(net_displacement(self.Z), net_displacement(ZQ), places=10)
        self.assertAlmostEqual(bounded_straightness(self.Z), bounded_straightness(ZQ), places=10)
        self.assertAlmostEqual(tortuosity(self.Z), tortuosity(ZQ), places=10)
        np.testing.assert_allclose(interval_speeds(self.Z, self.t), interval_speeds(ZQ, self.t), atol=1e-10)
        np.testing.assert_allclose(directional_cosines(self.Z), directional_cosines(ZQ), atol=1e-10)

    def test_similarity_equivariance_and_invariance(self) -> None:
        c = 3.75
        Q = random_orthogonal_matrix(8, self.rng)
        ZcQ = c * (Q @ self.Z.T).T
        self.assertAlmostEqual(total_path_length(ZcQ), c * total_path_length(self.Z), places=10)
        self.assertAlmostEqual(net_displacement(ZcQ), c * net_displacement(self.Z), places=10)
        self.assertAlmostEqual(bounded_straightness(ZcQ), bounded_straightness(self.Z), places=10)
        self.assertAlmostEqual(local_step_ratio(ZcQ, 2, 0), local_step_ratio(self.Z, 2, 0), places=10)
        np.testing.assert_array_equal(step_rank_order(ZcQ), step_rank_order(self.Z))
        np.testing.assert_array_equal(step_diff_signs(ZcQ), step_diff_signs(self.Z))

    def test_l2_normalization_removes_individual_scale(self) -> None:
        Z_shift = self.Z + 3.0
        Z_s1 = normalize_l2_sphere(Z_shift)
        Z_s2 = normalize_l2_sphere(4.2 * Z_shift)
        np.testing.assert_allclose(Z_s1, Z_s2, atol=1e-12)

    def test_diagonal_counterexample_R2_reverses_order(self) -> None:
        ZA = np.array([[0.0, 0.0], [1.0, 0.0]])
        ZB = np.array([[0.0, 0.0], [0.0, 1.0]])
        self.assertAlmostEqual(total_path_length(ZA), total_path_length(ZB))
        T = np.diag([3.0, 1.0])
        ZAp = (T @ ZA.T).T
        ZBp = (T @ ZB.T).T
        self.assertAlmostEqual(total_path_length(ZAp), 3.0)
        self.assertAlmostEqual(total_path_length(ZBp), 1.0)
        self.assertGreater(total_path_length(ZAp), total_path_length(ZBp))

    def test_gauge_identity_product_vs_acceleration(self) -> None:
        t = np.linspace(1.0, 10.0, 50)
        s = t + 0.15 * (t**2)
        omega = 1.0 + 0.3 * t
        omega_dot = np.full_like(t, 0.3)
        v_s = np.sin(t) + 2.0
        hp = 2.0 / (1.0 + 2.0 * s)
        hpp = -4.0 / ((1.0 + 2.0 * s) ** 2)
        omega_tilde = hp * omega
        v_s_tilde = v_s / hp
        omega_dot_tilde = hpp * (omega**2) + hp * omega_dot
        np.testing.assert_allclose(v_s_tilde * omega_tilde, v_s * omega, atol=1e-12)
        self.assertTrue(np.all(omega_dot > 0))
        self.assertTrue(np.any(omega_dot_tilde < 0))

    def test_transition_unit_dimension(self) -> None:
        q = build_transitions(self.Z, self.t)
        self.assertEqual(q["delta_t"].shape[0], self.Z.shape[0] - 1)
        self.assertEqual(q["delta_Z"].shape[0], self.Z.shape[0] - 1)
        self.assertEqual(q["Z_prev"].shape[0], self.Z.shape[0] - 1)

    def test_anchor_audit_detects_rotation_and_drift(self) -> None:
        A_ref = self.rng.normal(0, 1, size=(15, 8))
        aud_ok = audit_anchors(A_ref, A_ref)
        self.assertAlmostEqual(aud_ok["kendall_tau_pairs"], 1.0, places=10)
        self.assertAlmostEqual(aud_ok["rel_direct_displacement"], 0.0, places=10)
        # Inter-wave orthogonal rotation: pairwise tau_B is 1.0, but direct displacement > 0
        Q = random_orthogonal_matrix(8, self.rng)
        aud_rot = audit_anchors(A_ref, (Q @ A_ref.T).T)
        self.assertAlmostEqual(aud_rot["kendall_tau_pairs"], 1.0, places=10)
        self.assertGreater(aud_rot["rel_direct_displacement"], 0.5)

    def test_degenerate_cases_straightness_and_sphere(self) -> None:
        # Exact return (D = 0, L > 0): S_rect = 0, tortuosity is NaN
        Z_cycle = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 0.0]])
        self.assertAlmostEqual(bounded_straightness(Z_cycle), 0.0, places=12)
        self.assertTrue(np.isnan(tortuosity(Z_cycle)))
        # Stationary trajectory (L = 0, D = 0): S_rect is NaN
        Z_stat = np.ones((4, 3))
        self.assertTrue(np.isnan(bounded_straightness(Z_stat)))
        # Spherical normalization on a zero row returns NaN for that row
        Z_with_zero = np.array([[0.0, 0.0], [3.0, 4.0]])
        U = normalize_l2_sphere(Z_with_zero)
        self.assertTrue(np.all(np.isnan(U[0])))
        np.testing.assert_allclose(U[1], [0.6, 0.8], atol=1e-12)

    def test_extreme_scale_stability(self) -> None:
        s_ref = bounded_straightness(self.Z)
        r_ref = tortuosity(self.Z)
        cos_ref = directional_cosines(self.Z)
        sgn_ref = step_diff_signs(self.Z)
        u_ref = normalize_l2_sphere(self.Z)
        for c in (1e-13, 1e-6, 1.0, 10.0, 1e13):
            Zc = c * self.Z
            self.assertAlmostEqual(bounded_straightness(Zc), s_ref, places=11)
            self.assertAlmostEqual(tortuosity(Zc), r_ref, places=10)
            np.testing.assert_allclose(directional_cosines(Zc), cos_ref, atol=1e-11)
            np.testing.assert_array_equal(step_diff_signs(Zc), sgn_ref)
            np.testing.assert_allclose(normalize_l2_sphere(Zc), u_ref, atol=1e-11)

    def test_geodesic_vs_chord_pi_thirds(self) -> None:
        angles = np.array([0.0, np.pi / 3.0, 2.0 * np.pi / 3.0])
        U = np.column_stack([np.cos(angles), np.sin(angles)])
        self.assertAlmostEqual(angular_distance(U[0], U[1]), np.pi / 3.0, places=12)
        self.assertAlmostEqual(total_path_length(U), 2.0, places=12)
        self.assertAlmostEqual(geodesic_length(U), 2.0 * np.pi / 3.0, places=12)
        self.assertAlmostEqual(net_displacement(U), np.sqrt(3.0), places=12)
        self.assertAlmostEqual(geodesic_displacement(U), 2.0 * np.pi / 3.0, places=12)
        self.assertAlmostEqual(bounded_straightness(U), np.sqrt(3.0) / 2.0, places=12)
        self.assertAlmostEqual(geodesic_straightness(U), 1.0, places=12)
        self.assertLess(bounded_straightness(U), geodesic_straightness(U))

    def test_discrete_telescoping_gauge(self) -> None:
        t = np.array([0.0, 1.0, 3.0, 6.0, 10.0])
        s = np.array([1.0, 2.5, 5.0, 9.0, 15.0])
        Z = np.column_stack([s, 0.5 * s**2])
        dt = np.diff(t)
        ds = np.diff(s)
        dZ = np.diff(Z, axis=0)
        omega_hat = ds / dt
        v_s_hat = dZ / ds[:, None]
        np.testing.assert_allclose(v_s_hat * omega_hat[:, None], dZ / dt[:, None], atol=1e-12)


if __name__ == "__main__":
    unittest.main()
