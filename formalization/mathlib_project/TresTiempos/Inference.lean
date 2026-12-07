import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Data.Real.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
# TresTiempos.Inference

Lean 4 + Mathlib formalization of small-sample inference properties:
1. Combinatorial power bounds for permutation tests ($1 / m!$) and Cox–Stuart ($2 / 2^k$).
2. Algebraic identity of negative serial covariance over a linear functional $\mathbb{E}$.
3. Probabilistic proposition on a probability space $(\Omega, \mathbb{P})$ with explicit
   integrability and distinct-time uncorrelatedness hypotheses:
   $\mathbb{E}[(\Delta\epsilon_i)_j (\Delta\epsilon_{i+1})_k] = -\Sigma_{jk}$.
-/

namespace TresTiempos.Inference

open MeasureTheory

/-- Lower p-value bound for permutations of $m = 3$ transitions: $1 / 3! = 1/6 > 1/20$. -/
theorem p_min_permutacion_tres : (1 : ℝ) / (Nat.factorial 3 : ℝ) > (1 : ℝ) / 20 := by
  norm_num [Nat.factorial]

/-- With $m = 4$ transitions, the theoretical minimum $1 / 4! = 1/24$ falls below $\alpha = 0.05$. -/
theorem p_min_permutacion_cuatro : (1 : ℝ) / (Nat.factorial 4 : ℝ) < (1 : ℝ) / 20 := by
  norm_num [Nat.factorial]

/-- Two-sided Cox–Stuart bound: with $k \le 5$ pairs, $2 / 2^k > 0.05$. -/
theorem cox_stuart_cinco_pares_no_significativo : (2 : ℝ) / ((2 : ℝ) ^ 5) > (1 : ℝ) / 20 := by
  norm_num

/-- With $k = 6$ pairs, the two-sided Cox–Stuart test reaches $2 / 2^6 = 1/32 < 0.05$. -/
theorem cox_stuart_seis_pares_alcanza_alfa : (2 : ℝ) / ((2 : ℝ) ^ 6) < (1 : ℝ) / 20 := by
  norm_num

/-- Algebraic identity of negative serial covariance induced by differencing:
    for any linear functional $E$ with $E[e_1 f_2] = E[e_0 f_2] = E[e_0 f_1] = 0$
    and $E[e_1 f_1] = \sigma_{jk}$, we have $E[(e_1 - e_0)(f_2 - f_1)] = -\sigma_{jk}$. -/
theorem cov_diferencia_consecutiva_neg_sigma
    (E : ℝ → ℝ)
    (h_add : ∀ x y, E (x + y) = E x + E y)
    (h_neg : ∀ x, E (-x) = -E x)
    (e0 e1 f1 f2 sigma_jk : ℝ)
    (h12 : E (e1 * f2) = 0)
    (h02 : E (e0 * f2) = 0)
    (h01 : E (e0 * f1) = 0)
    (h11 : E (e1 * f1) = sigma_jk) :
    E ((e1 - e0) * (f2 - f1)) = -sigma_jk := by
  have h_expand : (e1 - e0) * (f2 - f1) = e1 * f2 + (-(e1 * f1)) + (-(e0 * f2) + e0 * f1) := by
    ring
  rw [h_expand, h_add, h_add, h_add, h_neg, h_neg, h12, h11, h02, h01]
  ring

/-- Probabilistic proposition on a measure space $(\Omega, \mathbb{P})$:
    under first-order integrability, centering ($\mathbb{E}[e_a]=\mathbb{E}[f_b]=0$),
    integrability of cross-products (second moments), uncorrelatedness across distinct
    time points, and common covariance $\mathbb{E}[e_{i+1} f_{i+1}] = \sigma_{jk}$,
    the differences $\Delta e = e_1 - e_0$ and $\Delta f = f_2 - f_1$ are centered and their
    exact covariance satisfies $\operatorname{Cov}(\Delta e, \Delta f) = -\sigma_{jk}$. -/
theorem cov_diferencia_consecutiva_prob
    {Ω : Type*} [MeasureSpace Ω] (ℙ : Measure Ω)
    (e0 e1 f1 f2 : Ω → ℝ) (sigma_jk : ℝ)
    (hie0 : Integrable e0 ℙ) (hie1 : Integrable e1 ℙ)
    (hif1 : Integrable f1 ℙ) (hif2 : Integrable f2 ℙ)
    (he0 : ∫ ω, e0 ω ∂ℙ = 0) (he1 : ∫ ω, e1 ω ∂ℙ = 0)
    (hf1 : ∫ ω, f1 ω ∂ℙ = 0) (hf2 : ∫ ω, f2 ω ∂ℙ = 0)
    (hi12 : Integrable (fun ω => e1 ω * f2 ω) ℙ)
    (hi11 : Integrable (fun ω => e1 ω * f1 ω) ℙ)
    (hi02 : Integrable (fun ω => e0 ω * f2 ω) ℙ)
    (hi01 : Integrable (fun ω => e0 ω * f1 ω) ℙ)
    (h12 : ∫ ω, e1 ω * f2 ω ∂ℙ = 0)
    (h02 : ∫ ω, e0 ω * f2 ω ∂ℙ = 0)
    (h01 : ∫ ω, e0 ω * f1 ω ∂ℙ = 0)
    (h11 : ∫ ω, e1 ω * f1 ω ∂ℙ = sigma_jk) :
    (∫ ω, (e1 ω - e0 ω) ∂ℙ = 0) ∧
    (∫ ω, (f2 ω - f1 ω) ∂ℙ = 0) ∧
    (∫ ω, ((e1 ω - e0 ω) - ∫ ω', (e1 ω' - e0 ω') ∂ℙ) *
          ((f2 ω - f1 ω) - ∫ ω', (f2 ω' - f1 ω') ∂ℙ) ∂ℙ = -sigma_jk) := by
  have hde_sub := integral_sub hie1 hie0
  have hdf_sub := integral_sub hif2 hif1
  try dsimp only [Pi.sub_apply] at hde_sub hdf_sub
  have hde0 : ∫ ω, (e1 ω - e0 ω) ∂ℙ = 0 := by rw [hde_sub, he1, he0, sub_zero]
  have hdf0 : ∫ ω, (f2 ω - f1 ω) ∂ℙ = 0 := by rw [hdf_sub, hf2, hf1, sub_zero]
  refine ⟨hde0, hdf0, ?_⟩
  simp_rw [hde0, hdf0, sub_zero]
  have h_fun :
      (fun ω => (e1 ω - e0 ω) * (f2 ω - f1 ω)) =
      (fun ω => (e1 ω * f2 ω - e1 ω * f1 ω) - (e0 ω * f2 ω - e0 ω * f1 ω)) := by
    ext ω
    ring
  rw [h_fun]
  have h1 := integral_sub hi12 hi11
  have h2 := integral_sub hi02 hi01
  have h3 := integral_sub (hi12.sub hi11) (hi02.sub hi01)
  try dsimp only [Pi.sub_apply] at h1 h2 h3
  rw [h3, h1, h2, h12, h11, h02, h01]
  ring

end TresTiempos.Inference
