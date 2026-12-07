# Lean 4 Formalization Status

**Compiler verified:** Lean **4.28.0** (`Release`; checked with `lean --version`).  
**Files:**
- Original preserved intact: `src/formal_verification/lean_verificacion.lean` (5 theorems, `exit 0`).
- Extended formalization (this audit): `src/formal_verification/formalizacion_extendida.lean` (14 declarations, `exit 0`, **zero `sorry`**, **zero `admit`**, **zero custom axioms**).

**Environment limitation:** `Mathlib` is not pre-installed in a local Lake workspace (`~/.ai4math/lean-workspace` absent; offline Schannel SSL blocks GitHub fetch). Consequently, all algebraic, 2D geometric, discrete gauge, dimensional blind-spot, and combinatorial theorems are machine-checked in pure Lean 4 core (`Init`), while continuous real-analysis results ($\mathbb{R}^m$ for arbitrary $m$, $\arccos/\sin$, $C^2$ derivatives) are explicitly classified as **conditional / pending Mathlib**.

---

## Axiom Audit (`#print axioms` in Lean 4.28.0)
| Theorem | Axioms Used | Status |
|---|---|---|
| `cuerda_normSq2` | `[propext, Quot.sound]` | Compiled (`0` sorry) |
| `esfera_cuerda_coseno` | `[propext, Quot.sound]` | Compiled (`0` sorry) |
| `rotacion90_preserva_dot2` | `[propext, Quot.sound]` | Compiled (`0` sorry) |
| `rectitud_invariante_escala` | `[propext]` | Compiled (`0` sorry) |
| `longitud_equivariante_escala` | `[propext]` | Compiled (`0` sorry) |
| `escala_positiva_preserva_orden` | `[propext]` | Compiled (`0` sorry) |
| `contraejemplo_inversion_orden_diag31` | None (constructive `decide`) | Compiled (`0` sorry) |
| `contraejemplo_rectitud_no_invariante_diag` | None (constructive `decide`) | Compiled (`0` sorry) |
| `gauge_producto_invariante` | `[propext]` | Compiled (`0` sorry) |
| `gauge_afin_preserva_signo_aceleracion` | `[propext]` | Compiled (`0` sorry) |
| `contraejemplo_gauge_concavo_invierte_signo` | None (constructive `decide`) | Compiled (`0` sorry) |
| `spearman_limite_np5` | None (constructive `decide`) | Compiled (`0` sorry) |
| `cox_stuart_imposible_k_le_5` | `[propext, Quot.sound]` | Compiled (`0` sorry) |
| `cox_stuart_umbral_k6` | None (constructive `decide`) | Compiled (`0` sorry) |
| `anclaje_punto_ciego_subespacio` | None (constructive `decide`) | Compiled (`0` sorry) |
