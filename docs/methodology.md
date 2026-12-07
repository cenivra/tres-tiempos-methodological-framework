# Methodology

![Longitudinal narrative embedding methodology](.../../../figures/methodology-cover.jpg)

This repository operationalizes a four-part measurement-theoretic framework for the analysis of longitudinal narrative embedding trajectories. Individual narratives are represented as vectors $Z_{pi}\in\mathbb{R}^{d}$ or, following $\ell_2$ normalization, as points $U_{pi}\in\mathbb{S}^{d-1}$, observed at strictly increasing times $t_{pi}^{\mathrm{obs}}$.

The methodology addresses four complementary aspects of longitudinal measurement: the definition of the transition unit, geometric admissibility of trajectory functionals, temporal reparameterization invariance, and instrumental stability and small-sample inference.

## 1. Transition Unit ($Q_{pi}$)

The elementary unit of analysis is the transition between two consecutive observations from the same participant. Each transition retains the initial and terminal representations, the elapsed observational time, and the corresponding displacement vector:

$$
Q_{pi} = \left( Z_{p,i-1}, Z_{pi}, \Delta t_{pi}^{\mathrm{obs}}, \Delta Z_{pi} \right), \qquad i = 2, \ldots, n_p.
$$

The `build_transitions` function in `src/metrics/trajectory_metrics.py` constructs these units and derives the associated Euclidean displacement magnitudes.

This representation preserves the temporal ordering of observations and provides the common computational basis for calculating trajectory functionals and examining changes between successive measurement occasions.

## 2. Geometric Admissibility

Trajectory metrics are evaluated according to their behavior under different transformation groups of the embedding space.

The framework considers Euclidean path length ($L$), net displacement ($D$), bounded straightness, interval speeds ($\rho_{pi}$), directional cosines, step-length rank ordering, signs of consecutive step-length differences, and geodesic functionals on the unit hypersphere ($L_{\mathrm{ang}}$, $D_{\mathrm{ang}}$, and $S_{\mathrm{ang}}$).

Bounded straightness is defined as:

$$
S_{\mathrm{rect}} = \frac{D}{L} \in [0, 1], \qquad L > 0.
$$

The admissibility of these functionals is examined under four transformation classes:

- **Orthogonal transformations ($O(d)$):** Preserve Euclidean distances and angles. Consequently, the corresponding scalar trajectory functionals remain invariant, while displacement vectors transform covariantly.

- **Global similarity transformations ($\mathcal{G}_{\mathrm{sim}}$):** Combine orthogonal transformations with uniform positive scaling. This distinction separates scale-equivariant quantities, such as path length and displacement, from dimensionless measures and directional properties that remain invariant.

- **Participant-specific similarity transformations ($\mathcal{G}_{\mathrm{sim}}^{P}$):** Allow scaling to differ between participants. These transformations affect the comparability and inter-individual ordering of magnitude-dependent trajectory measures. Individual $\ell_2$ normalization absorbs positive multiplicative scaling but does not generally eliminate prior translation effects.

- **Anisotropic transformations ($\mathcal{G}_{\mathrm{diag}}$, $\Lambda Q$):** Introduce non-uniform scaling and potential geometric distortion. Unlike orthogonal transformations and uniform similarities, anisotropic transformations can alter Euclidean trajectory functionals, including after hyperspherical normalization.

For normalized representations, the relationship between Euclidean chord distance and spherical angular distance is also considered:

$$
\lVert u - v \rVert_2 = 2\sin\left(\frac{d_{\mathrm{ang}}}{2}\right).
$$

These distinctions establish the transformation conditions under which trajectory measurements can be compared and interpreted.

## 3. Temporal Reparameterization (Gauge) Freedom

The framework distinguishes observed calendar time from latent temporal progression. Let $s$ represent latent time and $\omega$ the corresponding temporal scaling.

The observed velocity is expressed as:

$$
\frac{\mathrm{d}Z}{\mathrm{d}t_{\mathrm{obs}}} = v_s \cdot \omega.
$$

Under a smooth, strictly increasing reparameterization $\widetilde{s}=h(s)$, with $h\in C^2$ and $h'>0$, the product of latent trajectory velocity and temporal scaling remains invariant when both components are transformed consistently:

$$
\frac{\mathrm{d}Z}{\mathrm{d}t_{\mathrm{obs}}} = v_s \cdot \omega = \widetilde{v}_s \cdot \widetilde{\omega}.
$$

This invariance does not extend to every temporal quantity. Velocity ratios and discrete acceleration signs retain their invariance only under the affine subgroup, characterized by $h''\equiv0$.

This distinction is methodologically important because apparent changes in trajectory dynamics may depend on the temporal parameterization rather than on changes in the underlying trajectory itself.

## 4. Instrumental Drift and Small-Sample Inference

The final component addresses two sources of difficulty in longitudinal measurement: changes in the representational instrument across measurement waves and the inferential limitations of short individual time series.

**Instrumental calibration auditing**

Inter-wave stability is evaluated using a fixed set of contextualized anchor representations organized into matrices $A_w$.

The audit combines two complementary diagnostics:

- **Relative Frobenius displacement ($\Delta_A$):** Quantifies changes in anchor coordinates between measurement waves and is sensitive to inter-wave rotations and translations.

- **Pairwise Kendall rank stability ($\tau_B$):** Evaluates the preservation of the relative ordering of intra-wave pairwise anchor distances, providing information about changes in the geometric relationships among anchors.

The framework considers $K_A\geq d$ as a minimum dimensional coverage condition to address orthogonal subspace blind spots. However, the number of anchors alone does not guarantee full-rank coverage.

**Small-sample inference**

Individual trajectories provide only $n_p-1$ consecutive transitions. The framework therefore examines the combinatorial limitations of nonparametric trend inference in short series, particularly when $n_p\leq12$.

It also considers the negative lag-1 serial covariance induced by differencing observational errors:

$$
-\Sigma_{\epsilon}.
$$

This dependence is relevant because successive differences are not statistically independent, even when the original observational errors are independent.

Independent rank-based Monte Carlo calibration is used to examine the behavior of the inferential procedures under the specified dependence structure and synthetic conditions.

Together, these components establish the methodological basis for evaluating trajectory geometry, temporal comparability, instrumental stability, and inferential limitations in longitudinal narrative embedding studies.
