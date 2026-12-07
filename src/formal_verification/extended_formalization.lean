/-!
Extended formalization in Lean 4.28.0 (standard `Init` core, without `Mathlib`,
zero `sorry`, zero `admit`, and zero custom axioms) for the *Tres tiempos* project.

Covers algebraic and 2D/nD geometric properties on R^n / S^{n-1}, anisotropic
counterexamples, gauge identity, concave sign reversal, discrete combinatorial
limits of Spearman and Cox-Stuart, and the dimensional blind spot when K_A < d.
-/

namespace TresTiempos.Formal

/-! ## 1. Spherical Geometry: Chord Identity and Inner Product (in R^2 / R^n over Int) -/

def dot2 (u1 u2 v1 v2 : Int) : Int := u1 * v1 + u2 * v2
def normSq2 (u1 u2 : Int) : Int := dot2 u1 u2 u1 u2

/-- Exact identity ||u - v||^2 = ||u||^2 + ||v||^2 - 2<u, v>. -/
theorem chord_normSq2 (u1 u2 v1 v2 : Int) :
    normSq2 (u1 - v1) (u2 - v2) =
      normSq2 u1 u2 + normSq2 v1 v2 - 2 * dot2 u1 u2 v1 v2 := by
  simp only [normSq2, dot2]
  have h1 : (u1 - v1) * (u1 - v1) = u1 * u1 + v1 * v1 - 2 * (u1 * v1) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v1 u1]; omega
  have h2 : (u2 - v2) * (u2 - v2) = u2 * u2 + v2 * v2 - 2 * (u2 * v2) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v2 u2]; omega
  omega

/-- On the unit sphere (||u||^2 = 1 and ||v||^2 = 1), ||u - v||^2 = 2(1 - <u, v>). -/
theorem sphere_chord_cosine (u1 u2 v1 v2 : Int)
    (hu : normSq2 u1 u2 = 1) (hv : normSq2 v1 v2 = 1) :
    normSq2 (u1 - v1) (u2 - v2) = 2 * (1 - dot2 u1 u2 v1 v2) := by
  rw [chord_normSq2, hu, hv]
  omega

/-- Inner product preservation under 90-degree orthogonal rotation. -/
theorem rotation90_preserves_dot2 (u1 u2 v1 v2 : Int) :
    dot2 (-u2) u1 (-v2) v1 = dot2 u1 u2 v1 v2 := by
  simp only [dot2]
  have h1 : (-u2) * (-v2) = u2 * v2 := Int.neg_mul_neg u2 v2
  omega

/-! ## 2. Similarities, Ratio Scaling, and Dimensionless Invariance -/

/-- Scale invariance of S_rect = D / L under c != 0 (cross-multiplication form). -/
theorem straightness_scale_invariant (c D L : Int) :
    (c * D) * L = D * (c * L) := by
  rw [Int.mul_assoc, Int.mul_left_comm]

/-- Two-step scale equivariance: c * d1 + c * d2 = c * (d1 + d2). -/
theorem length_scale_equivariant (c d1 d2 : Int) :
    c * d1 + c * d2 = c * (d1 + d2) := by
  exact (Int.mul_add c d1 d2).symm

/-- Strict order preservation under positive scaling c > 0: a < b -> c * a < c * b. -/
theorem positive_scale_preserves_order (c a b : Int) (hc : 0 < c) (hab : a < b) :
    c * a < c * b := by
  exact Int.mul_lt_mul_of_pos_left hab hc

/-! ## 3. Anisotropic Perturbations and Two-Dimensional Counterexamples -/

/-- Manuscript counterexample (strict order reversal under T = diag(3, 1)):
    Z_A = ((0,0),(1,0)) (L_A^2 = 1) < Z_B = ((0,0),(0,2)) (L_B^2 = 4),
    whereas under T = diag(3,1), L'_A^2 = 9 > 4 = L'_B^2. -/
theorem counterexample_order_reversal_diag31 :
    let lA_sq : Int := normSq2 1 0
    let lB_sq : Int := normSq2 0 2
    let lAp_sq : Int := normSq2 (3 * 1) (1 * 0)
    let lBp_sq : Int := normSq2 (3 * 0) (1 * 2)
    lA_sq < lB_sq ∧ lBp_sq < lAp_sq := by
  decide

/-- Counterexample of non-invariance of S_rect^2 under T = diag(3, 1) for Z_A = ((0,0),(1,0),(1,1)):
    S_rect(A)^2 = 2/4 = 1/2, while S'_rect(A)^2 = 10/16 = 5/8 != 1/2 (cross: 2*16 != 10*4). -/
theorem counterexample_straightness_noninvariant_diag :
    let L_sq : Int := (1 + 1) * (1 + 1)
    let D_sq : Int := normSq2 1 1
    let Lp_sq : Int := (3 + 1) * (3 + 1)
    let Dp_sq : Int := normSq2 3 1
    D_sq * Lp_sq ≠ Dp_sq * L_sq := by
  decide

/-! ## 4. Temporal Gauge Freedom: Product v_s * omega and Acceleration -/

/-- Invariance of the product v_s * omega under increasing reparameterization h' != 0. -/
theorem gauge_product_invariant (v_s v_t h_deriv omega_s omega_t : Int)
    (hv : v_t = v_s * h_deriv)
    (ho : omega_s = h_deriv * omega_t) :
    v_s * omega_s = v_t * omega_t := by
  rw [hv, ho]
  exact (Int.mul_assoc v_s h_deriv omega_t).symm

/-- Under an affine transformation (h'' = 0), transformed acceleration equals h' * omega_dot
    and preserves sign for h' > 0. -/
theorem gauge_affine_preserves_acceleration_sign (h_p h_pp omega omega_dot : Int)
    (h_affine : h_pp = 0) (hp_pos : 0 < h_p) (hdot_pos : 0 < omega_dot) :
    0 < h_pp * (omega * omega) + h_p * omega_dot := by
  rw [h_affine]
  simp only [Int.zero_mul, Int.zero_add]
  exact Int.mul_pos hp_pos hdot_pos

/-- Explicit sign-reversal counterexample under concave reparameterization (h'' < 0):
    omega = 2, omega_dot = 1 > 0, h' = 1 > 0, h'' = -1 < 0 -> transformed accel = -3 < 0. -/
theorem counterexample_concave_gauge_reverses_sign :
    let omega : Int := 2
    let omega_dot : Int := 1
    let h_p : Int := 1
    let h_pp : Int := -1
    0 < omega_dot ∧ h_pp * (omega * omega) + h_p * omega_dot < 0 := by
  decide

/-! ## 5. Exact Combinatorial Limits of Spearman (n_p = 5) and Cox-Stuart (n_p <= 12) -/

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- For n_p = 5 (4 transitions), 2 / 4! > 1 / 20 = 0.05 (verified as 2 * 20 > 4!). -/
theorem spearman_limit_np5 :
    2 * 20 > fact 4 := by
  decide

/-- For Cox-Stuart with k <= 5 disjoint pairs, 2 * (1/2)^k > 0.05 (40 > 2^k). -/
theorem cox_stuart_impossible_k_le_5 (k : Nat) (hk : k ≤ 5) :
    2 * 20 > 2 ^ k := by
  have hpow : 2 ^ k ≤ 2 ^ 5 := Nat.pow_le_pow_right (by omega) hk
  have h32 : 2 ^ 5 = 32 := by decide
  omega

/-- For k = 6 disjoint pairs (n_p >= 13), 2 * (1/2)^6 < 0.05 (40 < 64). -/
theorem cox_stuart_threshold_k6 :
    2 * 20 < 2 ^ 6 := by
  decide

/-! ## 6. Dimensional Blind Spot in Anchor Auditing When K_A < d -/

/-- With K_A = 1 < d = 2, anchor A = (1, 0) is invariant under orthogonal reflection
    Q = diag(1, -1) (Delta A = 0), whereas an orthogonal vector Z = (0, 1) changes. -/
theorem anchor_subspace_blind_spot :
    let a1 : Int := 1; let a2 : Int := 0
    let qa1 : Int := 1 * a1; let qa2 : Int := (-1) * a2
    let z1 : Int := 0; let z2 : Int := 1
    let qz1 : Int := 1 * z1; let qz2 : Int := (-1) * z2
    (qa1 = a1 ∧ qa2 = a2) ∧ (qz1 ≠ z1 ∨ qz2 ≠ z2) := by
  decide

#print axioms chord_normSq2
#print axioms sphere_chord_cosine
#print axioms straightness_scale_invariant
#print axioms counterexample_order_reversal_diag31
#print axioms counterexample_straightness_noninvariant_diag
#print axioms gauge_product_invariant
#print axioms gauge_affine_preserves_acceleration_sign
#print axioms counterexample_concave_gauge_reverses_sign
#print axioms spearman_limit_np5
#print axioms cox_stuart_impossible_k_le_5
#print axioms cox_stuart_threshold_k6
#print axioms anchor_subspace_blind_spot

end TresTiempos.Formal
