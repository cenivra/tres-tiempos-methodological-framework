import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

/-!
# TresTiempos.Geometry

Lean 4 + Mathlib formalization of the geometric properties of the *Tres tiempos* framework:
1. Finite triangle inequality $0 \le D \le L$ and bounded straightness $S_{\mathrm{rect}} \in [0, 1]$.
2. General orthogonal invariance in $O(m)$ via linear isometries (`LinearIsometry`).
3. Scale equivariance $c > 0$ and invariance of $S_{\mathrm{rect}}$.
4. Chord-geodesic identity on $S^{m-1}$: $d_{\mathrm{ch}}(u, v) = 2 \sin(d_{\mathrm{ang}}(u, v) / 2)$
   and strict inequality $d_{\mathrm{ch}} < d_{\mathrm{ang}}$ for $d_{\mathrm{ang}} \in (0, \pi]$.
-/

namespace TresTiempos.Geometry

open scoped RealInnerProductSpace

section EuclideanTrayectoria

variable {E : Type*} [NormedAddCommGroup E]

/-- Total Euclidean path length of a discrete trajectory of `n + 1` points. -/
noncomputable def longitudTotal (n : ℕ) (z : ℕ → E) : ℝ :=
  ∑ i ∈ Finset.range n, dist (z i) (z (i + 1))

/-- Net displacement between the initial and final points. -/
noncomputable def desplazamientoNeto (n : ℕ) (z : ℕ → E) : ℝ :=
  dist (z 0) (z n)

/-- Bounded straightness $S_{\mathrm{rect}} = D / L$. -/
noncomputable def rectitudAcotada (n : ℕ) (z : ℕ → E) : ℝ :=
  desplazamientoNeto n z / longitudTotal n z

theorem longitudTotal_nonneg (n : ℕ) (z : ℕ → E) : 0 ≤ longitudTotal n z := by
  unfold longitudTotal
  exact Finset.sum_nonneg fun _ _ => dist_nonneg

theorem desplazamientoNeto_nonneg (n : ℕ) (z : ℕ → E) : 0 ≤ desplazamientoNeto n z :=
  dist_nonneg

/-- Discrete triangle inequality $D \le L$ for any finite number of steps. -/
theorem desplazamientoNeto_le_longitudTotal (n : ℕ) (z : ℕ → E) :
    desplazamientoNeto n z ≤ longitudTotal n z := by
  unfold desplazamientoNeto longitudTotal
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ]
    linarith [dist_triangle (z 0) (z k) (z (k + 1)), ih]

/-- Bounded straightness in $[0, 1]$ whenever $L > 0$. -/
theorem rectitudAcotada_mem_Icc {n : ℕ} {z : ℕ → E} (hL : 0 < longitudTotal n z) :
    0 ≤ rectitudAcotada n z ∧ rectitudAcotada n z ≤ 1 := by
  unfold rectitudAcotada
  refine ⟨div_nonneg (desplazamientoNeto_nonneg n z) hL.le, ?_⟩
  exact (div_le_one hL).mpr (desplazamientoNeto_le_longitudTotal n z)

end EuclideanTrayectoria

section InvarianciaOrtogonalYEscala

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Invariance of $L$, $D$, and $S_{\mathrm{rect}}$ under any linear isometry $Q \in O(E)$. -/
theorem invariancia_isometria_lineal (Q : E →ₗᵢ[ℝ] E) (n : ℕ) (z : ℕ → E) :
    longitudTotal n (fun i => Q (z i)) = longitudTotal n z ∧
    desplazamientoNeto n (fun i => Q (z i)) = desplazamientoNeto n z ∧
    rectitudAcotada n (fun i => Q (z i)) = rectitudAcotada n z := by
  have hL : longitudTotal n (fun i => Q (z i)) = longitudTotal n z := by
    unfold longitudTotal
    refine Finset.sum_congr rfl fun i _ => ?_
    exact Q.dist_map (z i) (z (i + 1))
  have hD : desplazamientoNeto n (fun i => Q (z i)) = desplazamientoNeto n z := by
    unfold desplazamientoNeto
    exact Q.dist_map (z 0) (z n)
  refine ⟨hL, hD, ?_⟩
  unfold rectitudAcotada
  rw [hL, hD]

/-- Positive scale equivariance $c > 0$ for $L$ and $D$, and invariance of $S_{\mathrm{rect}}$. -/
theorem escala_positiva {c : ℝ} (hc : 0 < c) (n : ℕ) (z : ℕ → E) :
    longitudTotal n (fun i => c • z i) = c * longitudTotal n z ∧
    desplazamientoNeto n (fun i => c • z i) = c * desplazamientoNeto n z ∧
    rectitudAcotada n (fun i => c • z i) = rectitudAcotada n z := by
  have hdist : ∀ x y : E, dist (c • x) (c • y) = c * dist x y := by
    intro x y
    rw [dist_eq_norm, dist_eq_norm, ← smul_sub, norm_smul, Real.norm_of_nonneg hc.le]
  have hL : longitudTotal n (fun i => c • z i) = c * longitudTotal n z := by
    unfold longitudTotal
    simp_rw [hdist]
    rw [← Finset.mul_sum]
  have hD : desplazamientoNeto n (fun i => c • z i) = c * desplazamientoNeto n z := by
    unfold desplazamientoNeto
    exact hdist (z 0) (z n)
  refine ⟨hL, hD, ?_⟩
  unfold rectitudAcotada
  rw [hL, hD]
  by_cases h0 : longitudTotal n z = 0
  · simp [h0]
  · exact mul_div_mul_left (desplazamientoNeto n z) (longitudTotal n z) hc.ne'

end InvarianciaOrtogonalYEscala

section EsferaGeodesica

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Geodesic angular distance $d_{\mathrm{ang}}(u, v) = \arccos\langle u, v\rangle$. -/
noncomputable def distanciaAngular (u v : E) : ℝ :=
  Real.arccos ⟪u, v⟫

/-- Chord distance on $S^{m-1}$: $d_{\mathrm{ch}}(u, v) = \|u - v\|_2$. -/
noncomputable def distanciaCuerda (u v : E) : ℝ :=
  ‖u - v‖

/-- Exact chord-geodesic identity for unit vectors:
    $d_{\mathrm{ch}}(u, v) = 2 \sin(d_{\mathrm{ang}}(u, v) / 2)$. -/
theorem cuerda_eq_dos_sin_mitad_angular {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    distanciaCuerda u v = 2 * Real.sin (distanciaAngular u v / 2) := by
  unfold distanciaCuerda distanciaAngular
  have h_inner_abs : |⟪u, v⟫| ≤ 1 := by
    simpa [hu, hv] using abs_real_inner_le_norm u v
  have h_le1 : ⟪u, v⟫ ≤ 1 := (abs_le.mp h_inner_abs).2
  have h_ge_neg1 : -1 ≤ ⟪u, v⟫ := (abs_le.mp h_inner_abs).1
  have h_arccos_nonneg : 0 ≤ Real.arccos ⟪u, v⟫ := Real.arccos_nonneg _
  have h_arccos_le_pi : Real.arccos ⟪u, v⟫ ≤ Real.pi := Real.arccos_le_pi _
  have h_sin_nonneg : 0 ≤ Real.sin (Real.arccos ⟪u, v⟫ / 2) :=
    Real.sin_nonneg_of_nonneg_of_le_pi (by linarith) (by linarith)
  have h_rhs_nonneg : 0 ≤ 2 * Real.sin (Real.arccos ⟪u, v⟫ / 2) := by linarith
  have h_sq_lhs : ‖u - v‖ ^ 2 = 2 - 2 * ⟪u, v⟫ := by
    have hu2 : ⟪u, u⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hu]; norm_num
    have hv2 : ⟪v, v⟫ = 1 := by rw [real_inner_self_eq_norm_sq, hv]; norm_num
    rw [← real_inner_self_eq_norm_sq, inner_sub_left, inner_sub_right, inner_sub_right,
      hu2, hv2, real_inner_comm v u]
    ring
  have h_cos_arccos : Real.cos (Real.arccos ⟪u, v⟫) = ⟪u, v⟫ :=
    Real.cos_arccos h_ge_neg1 h_le1
  have h_sq_rhs : (2 * Real.sin (Real.arccos ⟪u, v⟫ / 2)) ^ 2 = 2 - 2 * ⟪u, v⟫ := by
    have h2 : 2 * (Real.arccos ⟪u, v⟫ / 2) = Real.arccos ⟪u, v⟫ := by ring
    have hcos := Real.cos_two_mul (Real.arccos ⟪u, v⟫ / 2)
    rw [h2, h_cos_arccos] at hcos
    have hpyth := Real.sin_sq_add_cos_sq (Real.arccos ⟪u, v⟫ / 2)
    linarith
  have h_sq_eq : ‖u - v‖ ^ 2 = (2 * Real.sin (Real.arccos ⟪u, v⟫ / 2)) ^ 2 := by
    rw [h_sq_lhs, h_sq_rhs]
  exact (sq_eq_sq₀ (norm_nonneg _) h_rhs_nonneg).mp h_sq_eq

/-- Universal bound $d_{\mathrm{ch}}(u, v) \le d_{\mathrm{ang}}(u, v)$ on $S^{m-1}$. -/
theorem cuerda_le_angular {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    distanciaCuerda u v ≤ distanciaAngular u v := by
  rw [cuerda_eq_dos_sin_mitad_angular hu hv]
  have h_nonneg : 0 ≤ distanciaAngular u v / 2 :=
    div_nonneg (Real.arccos_nonneg _) (by norm_num)
  have h_sin := Real.sin_le h_nonneg
  linarith

/-- Strict inequality $d_{\mathrm{ch}}(u, v) < d_{\mathrm{ang}}(u, v)$ when $u \ne v$ on $S^{m-1}$. -/
theorem cuerda_lt_angular {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (hne : u ≠ v) :
    distanciaCuerda u v < distanciaAngular u v := by
  rw [cuerda_eq_dos_sin_mitad_angular hu hv]
  have h_pos_dist : 0 < distanciaCuerda u v := norm_pos_iff.mpr (sub_ne_zero.mpr hne)
  have h_ang_pos : 0 < distanciaAngular u v := by
    by_contra hle
    push_neg at hle
    have h0 : distanciaAngular u v = 0 := le_antisymm hle (Real.arccos_nonneg _)
    have hle_c := cuerda_le_angular hu hv
    rw [h0] at hle_c
    linarith
  have h_sin_lt := Real.sin_lt (div_pos h_ang_pos (by norm_num : (0 : ℝ) < 2))
  linarith

end EsferaGeodesica

end TresTiempos.Geometry
