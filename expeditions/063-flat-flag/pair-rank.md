# Quartic coefficient rank four requires at least three cyclic orbits

Finite exclusion for E of order 128, conditional on the elementary
[rank and scalar reductions](third-rank.md). Novelty unknown. The
test needs neither the pin nor the lower spectral constraints. As
before the quartic part has only odd exponents and the support bound
is 32. Rank refers to the binary span L of the top coefficient values
in binary coordinates, distinct from the span of all outputs.

## Coverage

Use the rank-four parametrization with exactly two nonzero orbit
scalars. Choose their masks t,u from 7,11,13,19,21, with t<u.
Normalize the output space L by multiplication with a nonzero field
scalar. This preserves the hypotheses under test. For the selected
basis of the normalized L, changing the input by Y↦hY multiplies
b_J by h to the power minus the mask of J, since the exponent is
the complement. Thus the first scalar can be set to one and the
second ranges over all z in E*. Both normalizations ignore the pin
legitimately for an exclusion over this larger class.

The [checker](pair_rank.py) uses the polynomial basis modulo Z⁷+Z+1,
low bit constant. To list the binary four-spaces up to scaling it
first ensures that 1 belongs to the space, then completes this
vector by three independent elements with zero constant bit. Every
normalized space permits such a basis by subtraction of 1. All
nonzero scalar multiples of each new space are marked. The 93
representatives cover 11,811 distinct four-spaces. This agrees with
the count (127·126·124·120)/(15·14·12·8) from ordered bases.

For each representative and each of the 15 nonzero binary
combinations of the four projections, take the corresponding sums
a,b of the deleted-column determinants for masks t,u. The Boolean
top is that of

    Tr(a Y^(127−t) + z b Y^(127−u)).

If both coefficients vanish the proposed quartic rank fails. The
checker finds no such combination. With one nonzero coefficient use
the conservative weight lower bound 18 from the single-orbit argument.
Otherwise rescale the scalar input alone to normalize its top to

    Tr(Y^(127−t) + v Y^(127−u)),     v = z b a^(−u/t),

where division in the exponent is modulo 127. This last change of
variables is only for bounding one projected weight. We do not
apply different changes of variables to a joint support.

## Weight test and boundary

Compute the 127 nonzero binary contraction ranks for each of the
1,270 normalized two-term tops. Lower terms do not affect these
matrices. For a putative even weight w≥8 and a cut of rank r>0,
both sides have size at least r+2 by the first-moment argument.
Use 8 as a universal starting bound by restricting to the four bits
of a top binary monomial and fixing the remaining three arbitrarily.
The limit on absolute Walsh sum is dᵣ=w−2(r+2), or d₀=w for a
rank-zero cut. With hᵣ the rank histogram require all used limits
nonnegative and

    w² + Σᵣ hᵣ dᵣ² ≥ 128 w.

This is a necessary Parseval inequality. The smallest passing weight
is only a lower bound. In particular there is no need to search all
degree-three remainders.

The [output](pair_rank.json) gives histograms of these bounds and
of their sums for all 93·10·127 = 118,110 normalized parameter
choices. Exactly 118,109 sums exceed 256, whereas at most eight
of the fifteen projections are nonzero at each of at most 32 points.

For the sole equality case, masks 11 and 21, z=1 and basis
(1,2,48,68), the individual weights would all have to attain their
bounds. Let wⱼ be the weight of the projection with binary label j,
and nₕ count inputs at which the four projected bits have value h.
For every nonzero four-bit label h, character orthogonality gives

    8 nₕ = −Σ_{j≠0} (−1)^(j·h) wⱼ.

The computed right side at h=1 is 20, which is impossible. This
removes the last equality case without assuming that the cut bounds
are sharp. It does not decide rank four with three or more orbits
or higher ranks.

Run beside [rank_check.py](rank_check.py) with ordinary Python 3.10+
and with optimization enabled. Compare both outputs to the JSON.

    python3 pair_rank.py
    python3 -O pair_rank.py
