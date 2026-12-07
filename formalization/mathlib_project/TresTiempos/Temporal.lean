import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Order.Monotone.Basic

/-!
# TresTiempos.Temporal

Lean 4 + Mathlib formalization of the temporal module:
1. Continuous chain rule $\frac{\mathrm{d}}{\mathrm{d}t}(\gamma \circ s)(t) = \omega(t) \cdot v_s(s(t))$.
2. Second-derivative ($C^2$) gauge transformation:
   $\dot{\widetilde{\omega}}(t) = h''(s(t))\, \omega(t)^2 + h'(s(t))\, \dot{\omega}(t)$.
3. Strict monotonicity of $h(s) = \frac{1}{2} s^2$ on the restricted domain $s > 0$.
4. Discrete telescoping identity $\hat{\omega}_i \cdot \hat{v}_{s,i} = \Delta Z_i / \Delta t_i$.
-/

namespace TresTiempos.Temporal

section Continuo

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Continuous chain rule for observed velocity: $\frac{d}{dt}\gamma(s(t)) = \omega(t) \cdot v_s$. -/
theorem velocidad_observada_chain_rule
    {s : ℝ → ℝ} {γ : ℝ → E} {t ω : ℝ} {v_s : E}
    (hγ : HasDerivAt γ v_s (s t))
    (hs : HasDerivAt s ω t) :
    HasDerivAt (fun τ => γ (s τ)) (ω • v_s) t :=
  hγ.scomp t hs

/-- $C^2$ gauge transformation of latent acceleration when $s'(t) = \omega(t)$ and $\omega'(t) = \dot{\omega}$:
    $\dot{\widetilde{\omega}}(t) = h''(s(t))\,\omega(t)^2 + h'(s(t))\,\dot{\omega}$. -/
theorem aceleracion_gauge_C2
    {s ω h' : ℝ → ℝ} {t ω_dot h'' : ℝ}
    (hs : HasDerivAt s (ω t) t)
    (hω : HasDerivAt ω ω_dot t)
    (hh' : HasDerivAt h' h'' (s t)) :
    HasDerivAt (fun τ => h' (s τ) * ω τ) (h'' * (ω t) ^ 2 + h' (s t) * ω_dot) t := by
  have hcomp : HasDerivAt (fun τ => h' (s τ)) (h'' * ω t) t := hh'.comp t hs
  have hmul := hcomp.mul hω
  convert hmul using 1
  ring

/-- The quadratic function $h(s) = \frac{1}{2} s^2$ is strictly increasing on $s > 0$. -/
theorem cuad_strictMonoOn_pos :
    StrictMonoOn (fun s : ℝ => (1 / 2 : ℝ) * s ^ 2) (Set.Ioi 0) := by
  intro a ha b hb hab
  have ha0 : 0 < a := ha
  have hsq : a ^ 2 < b ^ 2 := by nlinarith
  nlinarith

end Continuo

section Discreto

variable {E : Type*} [AddCommGroup E] [Module ℝ E]

/-- Exact discrete telescoping identity $\hat{\omega}_i \cdot \hat{v}_{s,i} = \Delta Z_i / \Delta t_i$
    for $\Delta s_i \ne 0$ and $\Delta t_i \ne 0$. -/
theorem telescopica_discreta
    (ΔZ : E) {Δs Δt : ℝ} (hΔs : Δs ≠ 0) :
    (Δs / Δt) • ((Δs⁻¹) • ΔZ) = (Δt⁻¹) • ΔZ := by
  rw [smul_smul]
  congr 1
  field_simp [hΔs]

end Discreto

end TresTiempos.Temporal
