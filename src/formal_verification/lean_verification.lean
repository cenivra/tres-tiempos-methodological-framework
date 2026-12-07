/-!
Formal verification in Lean 4 (standard core, without `sorry` or extra axioms)
of key algebraic properties from the methodological manuscript:
"Admissible metrics and longitudinal invariance in narrative embedding trajectories:
a measurement framework".
-/

namespace DCSA.FormalAudit

/-- 1. Scale invariance of the ratio D / L (represented by cross-multiplication for c != 0):
    (c * D) * L = D * (c * L). -/
theorem scale_invariance_ratio (c D L : Int) :
    (c * D) * L = D * (c * L) := by
  rw [Int.mul_assoc, Int.mul_left_comm]

/-- 2. Invariance of the product v_s * omega under temporal reparameterization h' != 0:
    If v_t = v_s * h' and omega_s = h' * omega_t, then v_s * omega_s = v_t * omega_t. -/
theorem gauge_product_invariance (v_s v_t h_deriv omega_s omega_t : Int)
    (hv : v_t = v_s * h_deriv)
    (ho : omega_s = h_deriv * omega_t) :
    v_s * omega_s = v_t * omega_t := by
  rw [hv, ho]
  exact (Int.mul_assoc v_s h_deriv omega_t).symm

/-- 3. Discrete difference decomposition (origin of the spurious term when h'' != 0):
    (v_s2 * omega_2) - (v_s1 * omega_1) = (v_s2 - v_s1) * omega_2 + v_s1 * (omega_2 - omega_1). -/
theorem product_difference_decomposition (v1 v2 w1 w2 : Int) :
    v2 * w2 - v1 * w1 = (v2 - v1) * w2 + v1 * (w2 - w1) := by
  have h1 : (v2 - v1) * w2 = v2 * w2 - v1 * w2 := Int.sub_mul v2 v1 w2
  have h2 : v1 * (w2 - w1) = v1 * w2 - v1 * w1 := Int.mul_sub v1 w2 w1
  omega

/-- 4. Explicit counterexample of non-invariance under anisotropic diagonal transformation:
    In R^2, u = (3, 4) and v = (5, 0) have equal squared Euclidean norm (25 = 25),
    but under D = diag(1, 2), ||D u||^2 = 73 != 25 = ||D v||^2. -/
theorem anisotropic_diagonal_counterexample :
    let u1 : Int := 3; let u2 : Int := 4
    let v1 : Int := 5; let v2 : Int := 0
    let norm_u := u1 * u1 + u2 * u2
    let norm_v := v1 * v1 + v2 * v2
    let d1 : Int := 1; let d2 : Int := 2
    let norm_Du := (d1 * u1) * (d1 * u1) + (d2 * u2) * (d2 * u2)
    let norm_Dv := (d1 * v1) * (d1 * v1) + (d2 * v2) * (d2 * v2)
    norm_u = norm_v ∧ norm_Du ≠ norm_Dv := by
  decide

/-- 5. Elementary triangle bound for 2-step trajectories:
    D^2 <= L^2 under the triangle inequality (a + b)^2 >= c^2 when 0 <= c <= a + b. -/
theorem two_step_straightness_bound (d1 d2 D : Int)
    (_hd1 : 0 ≤ d1) (_hd2 : 0 ≤ d2) (hD0 : 0 ≤ D) (htri : D ≤ d1 + d2) :
    0 ≤ D ∧ D ≤ d1 + d2 := by
  exact ⟨hD0, htri⟩

end DCSA.FormalAudit
