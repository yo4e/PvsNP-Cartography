# Conclusion — few products cannot scale the degree-four witness

Expedition 060 turns the geometry found in 059 into a growing-dimension
obstruction. The three-product construction cannot retain inverse degree
four beyond five seed bits, even if its binary factors and field amplitudes
are allowed to become dependent. The decision is to park fixed-product
padding and pursue a mechanism whose product count or output complexity
grows with the parameters.

These are written internal deductions with finite exact controls and
adversarial review. Novelty is unknown. There is no new Lean verification,
external mathematical acceptance, unrestricted reciprocal classification,
or improvement to the full verifier bound.

## The mathematical change

Let `E=GF(2^b) subset F=GF(2^(ab))`, `a,b>=2`, and let `G:E->F` be pinned
by `G(0)=0`. For its canonical coefficients, the exact inverse degree is

    D=C_a(G)=max_(c_e!=0) [a wt_2(e)+v_2(e)-1].

Write `r=dim_GF(2) span G(E)` and `rho=min(r,b)`. The results concern this
norm seed. Applying them to an initially nonsymmetric inverse requires
the complete norm-fiber cover hypothesis; averaging need not preserve
the original word's output rank or individual errors inside the cover.

**Output dimension limits the benefit of field-valued errors.** Every
nonzero Boolean projection satisfies

    C_a(lambda G) <= D+rho-1.

A subspace-vanisher identity gives a recurrence on each Frobenius exponent
orbit: an active orbit cannot contain `r` consecutive zero coefficients.
This is enough to bound the cost of completing its rotations. The `r-1`
loss is sharp at every `1<=r<=b`, witnessed by scaled linearized vanishers
of kernels of dimension `b-r`. Fixing `lambda(1)=1` preserves every success.
The statement always controls the inverse; at the top degree endpoint a
Boolean flag can require one more degree.

**An actual flat scalar component forces a stronger bound.** If some
binary output functional maps `R=1+G` to a nonempty proper affine-flat
indicator of codimension `h`, then

    D >= (a-1)h+b-rho.

In particular, a sum of `t` flat indicators with independent amplitudes
obeys `D>=(a-1)max_i h_i+b-t`, regardless of their overlap or factor
dependencies. At precision `2^(-s)`, saving `Delta` below the fixed-split
codimension-`s` flat benchmark requires at least `Delta+1` output dimensions
and independent amplitudes. The independence condition is essential for
isolating the displayed flats; equal amplitudes can merge them.

**For quadratic products, even amplitude independence is unnecessary.**
Suppose `G` is an arbitrary affine function plus `t` weighted products of
binary-valued affine forms. If its actual quadratic part is nonzero, then

    D >= max(2a-1, 2a+b-t-2).

The proof uses consecutive Moore rows and the dimension of isotropic
subspaces for a nondegenerate alternating form. It permits all factor and
amplitude dependencies. Thus `a=2,D=4` requires `t>=b-2`. The 059 witness
attains this bound at `b=5,t=3`; no change of weights, orientations, or
affine correction can retain cap four with three products for `b>=6`.
This is a bound for a specified binary-product representation, not for
unrestricted circuit size or for field-valued product gates.

**Precision imposes a rank cost even without flat components.** Put
`m=b-s+1`, `1<=s<=b`, and

    B_(a,b,s)=a(s-1)-2+min_(1<=j<=m)[a j+ceil(m/j)].

If the nonzero seed error is at most `2^(-s)`, then
`D+rho-1>=B_(a,b,s)`. This follows from the leading exponent of the
projected error polynomial and its cyclic zero gaps. It is a lower bound,
not a determination of the unrestricted Boolean optimum. At
`a=v,b=v^3,s=v^2`, approaching `D=as+O(a)` requires `r>=2v^2-O(v)`.
The earlier exclusion of degree `O(v^2)` at this split remains in force;
no new construction follows from these necessary conditions.

[Full statements, proofs, endpoints, and hypotheses](theory.md)

## Positive and negative controls

The classical quadratic norm-trace family, with `b=2h`, has output rank
one, exactly `h` binary products up to an affine correction, and inverse
degree `2a+h-2`. It attains the quadratic-product bound. This is a known
Niho bent family and the existing construction under a nested norm split;
it is explicitly not claimed as a new construction. It also refutes the
overstatement that bounded output rank alone prevents every improvement
over the prescribed-flat benchmark. [Primary-source audit](source-audit.md)

Exact finite controls include all 4,096 pinned maps `GF(4)->GF(16)`, their
53,760 nonzero binary projections, 63 representative sharp-rank fixtures,
960 sampled product representations, and 26 norm-trace fixtures. A second
implementation measures the actual inverse degree on full ambient truth
tables without using the weighted spectrum formula. Normal and optimized
Python runs reproduce their stored JSON exactly. These bounded controls
corroborate the proofs; the sampled cases are not an exhaustive classification.

For the fixed 059 coordinate diagram padded to larger seed fields, the
support density stays `9/16`, but the inverse degree does not stay four:

| Seed bits b | Original weights 1,3,9 | Best independent weights in GF(2^b) for this layout |
|---|---:|---:|
| 5 | 4 | 4 |
| 6 | 7 | 6 |
| 7 | 8 | 7 |
| 8 | 9 | 8 |
| 9 | 10 | 9 |
| 10 | 11 | 10 |

The optimum column is only over the named layout's seed-field weights.
It is not an optimum over orientations, arbitrary seeds, or ambient-field
weights. Complete GF(1024) and GF(4096) evaluation confirms the first two
original-weight degrees, with 561 and 2275 failed nonzero addresses.
[Finite definitions and reproduction](finite.md)

The graveyard preserves failures caused by equating support geometry with
weighted degree, dropping amplitude independence in the flat corollary,
forgetting that a quadratic part may cancel, and allowing field-valued
factors in the binary-product theorem.
[Counterexamples and salvage](../../graveyard/060-spectral-support-shortcuts.md)

## Disposition and next entry

Park three-product padding as a bounded-degree scaling route. The next
useful target is an increasing-product family with both spectral
cancellation and high-success support under control, or a higher-degree
residual without flat scalar components and with sufficient output rank.
Before treating such a family as new, check whether it merely refactors
the known norm construction through a smaller field.

[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remains open.
The 055 aligned full-proof upper bound, the general `O(d+log k)` converse,
the machine-image problem, and the complexity-class separation question
retain their prior status. [Execution and review](log.md)
