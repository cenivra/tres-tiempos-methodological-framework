# Mathematical Framework Summary

![Mathematical framework for longitudinal narrative embedding trajectories](.../../../figures/mathematical-framework-cover.jpg)

This document summarizes the mathematical definitions, measurement properties, and transformation conditions implemented in the trajectory metrics module.

The framework addresses the construction of longitudinal trajectory measures, their behavior under geometric transformations, temporal reparameterization, and the stability of fixed-anchor representations.

The computational implementation is located in `src/metrics/trajectory_metrics.py`. Selected algebraic properties are independently formalized in `src/formal_verification/lean_verification.lean`; the Lean file does not constitute a formal proof of every property summarized here.

## 1. Transition Unit and Trajectory Functionals

For an individual $p$ observed at strictly increasing timestamps, with projected representations $Z_{pi}\in\mathbb{R}^{m}$, the elementary unit of analysis is the transition between consecutive observations.

The transition unit is:

$$Q_{pi} = \left( Z_{p,i-1}, Z_{pi}, \Delta t^{\mathrm{obs}}_{pi}, \Delta Z_{pi} \right), \qquad i = 2, \ldots, n_p.$$

A trajectory containing $n_p$ observations therefore provides $n_p-1$ transitions.

The principal trajectory functionals are:

- **Total path length ($L$):**

$$
L = \sum_{i=2}^{n_p} \lVert \Delta Z_{pi} \rVert_2.
$$

- **Net displacement ($D$):**

$$
D = \lVert Z_{pn_p} - Z_{p1} \rVert_2.
$$

- **Bounded straightness ($S_{\mathrm{rect}}$):**

$$
S_{\mathrm{rect}} = \frac{D}{L} \in [0, 1], \qquad L > 0.
$$

The implementation uses maximum-step scaling to improve numerical stability. Stationary trajectories or trajectories with an invalid scaling value return `NaN`. Closed trajectories with positive path length have $S_{\mathrm{rect}}=0$.

- **Mean transition speed ($\rho_{pi}$):**

$$
\rho_{pi} = \frac{\lVert \Delta Z_{pi} \rVert_2}{\Delta t^{\mathrm{obs}}_{pi}}.
$$

- **Directional cosine:** Measures the directional relationship between consecutive non-null displacement vectors, excluding transitions with zero displacement.

## 2. Transformation Groups and Measurement Invariance

The admissibility of trajectory functionals depends on the transformation applied to the embedding space.

**Orthogonal transformations — $O(m)$**

Euclidean distances and angles are preserved under orthogonal transformations. Consequently, $L$, $D$, $S_{\mathrm{rect}}$, transition speeds, mean speed, and directional cosines remain invariant. Displacement vectors transform covariantly.

**Global similarity transformations**

Consider:

$$
\mathcal{G}_{\mathrm{sim}} = \lbrace cQ : c > 0,\ Q \in O(m) \rbrace.
$$

Under uniform positive scaling, $L$, $D$, and mean transition speed are scale-equivariant. Bounded straightness, directional cosines, step-length rank ordering, and the signs of consecutive step-length differences remain invariant.

**Cohort-specific similarity transformations**

When the scale factor varies between individuals ($c_pQ$), path lengths, displacement magnitudes, and mean speeds are no longer directly comparable in their inter-individual rank ordering.

Individual $\ell_2$ normalization onto $\mathbb{S}^{m-1}$ absorbs positive multiplicative scaling, provided no prior translation has altered the representation. Normalization does not eliminate translation effects.

On the unit hypersphere, the Euclidean metric corresponds to chord distance, related to angular geodesic distance by:

$$
\lVert u - v \rVert_2 = 2\sin\left(\frac{d_{\mathrm{ang}}}{2}\right).
$$

**Anisotropic transformations**

Non-uniform scaling, represented by $\mathcal{G}_{\mathrm{diag}}$ or $\Lambda Q$ with condition number $\kappa>1$, can alter Euclidean distances, trajectory geometry, and relative functional values.

Importantly, subsequent $\ell_2$ normalization does not generally eliminate anisotropic distortion.

## 3. Temporal Gauge Freedom and Instrumental Calibration

**Temporal reparameterization**

Under a smooth, strictly increasing transformation of latent time:

$$
\widetilde{s}=h(s),
\qquad
h\in C^2,
\qquad
h'>0,
$$

the observed velocity retains the invariant product:

$$
\frac{\mathrm{d}Z}{\mathrm{d}t_{\mathrm{obs}}} = v_s \cdot \omega = \widetilde{v}_s \cdot \widetilde{\omega}.
$$

However, acceleration-related quantities transform according to:

$$
\dot{\widetilde{\omega}} = h''(s)\omega^2 + h'(s)\dot{\omega}.
$$

Consequently, acceleration signs and speed ratios are preserved only under the affine subgroup, where $h''\equiv0$.

**Fixed-anchor calibration audit**

Longitudinal calibration stability is examined using a fixed set of contextualized anchor representations $A_w$ across measurement waves.

The audit combines:

- **Relative Frobenius displacement:** Quantifies direct inter-wave changes in anchor coordinates and is sensitive to rotations and translations.

$$
\frac{\|A_w-A_1\|_F}
{\|A_1\|_F}.
$$

- **Pairwise rank stability:** Kendall's $\tau_B$ evaluates the preservation of the relative ordering of intra-wave pairwise anchor distances.

- **Relative pairwise disparity:** Quantifies changes in the pairwise distance vectors between reference and subsequent waves.

These diagnostics provide complementary information about coordinate displacement and preservation of inter-anchor geometric relationships.

## 4. Implementation and Formalization

The mathematical definitions are implemented in:

`src/metrics/trajectory_metrics.py`

Selected algebraic properties are formally verified in:

`src/formal_verification/lean_verification.lean`

The computational implementation and Lean formalization have complementary roles: the former provides operational measurement procedures, while the latter checks selected mathematical identities and counterexamples.
