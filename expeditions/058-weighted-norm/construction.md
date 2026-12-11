# Weighted quadratic trace products: a bounded construction obstruction

Status: a written internal deduction, with novelty unknown. This is the
Explorer branch followed by a Skeptic check. It does not improve the
reciprocal upper bound. It excludes a concrete nonlinear support construction
that the fixed-subspace theorem alone does not cover.

## The proposed weighted seed

Let E=GF(2^b) be a subfield of F=GF(2^k), with k=ab and a≥2. Write
M=(2^k−1)/(2^b−1), N(x)=x^M. A seed G:E→F with G(0)=0 supplies

    U(0)=0,                 U(x)=G(N(x))/x  (x≠0).

For a nonzero coefficient of Y^e in the canonical expansion of G, its
contribution to the degree of U is

    a wt_2(e)+ν_2(e)−1.                                     (1)

This follows because M e repeats the b-bit string of e exactly a times,
and subtracting one removes its least significant one and fills the zeros
below it. Different e give distinct canonical exponents M e−1. The
formula holds for coefficients anywhere in F; no Boolean rotation closure
is assumed. [Spectrum and origin conditions](spectrum.md)

Put R=1+G. Success means R=0, while R(0)=1. A tempting residual is

    R(y)=A(y)+c B(y),
    A=(1+ℓ_1)(1+ℓ_2),       B=ℓ_3 ℓ_4,

where the ℓ_i are independent binary linear forms on E and c∉{0,1}.
The two products each have support density 1/4, and their intersection
has density 1/16. Since nonzero values cannot cancel, R has support
density 7/16. At b=5 its support has 14 points, including zero. Thus G
is one on 18 of the 31 nonzero seed values. The Boolean flag P=A after
norm composition introduces no errors outside this union and has degree
2a. This has an adequate error density for precision s=1.

At a=2,b=5, an inverse degree cap four would require the three quadratic
seed coefficients at e=12,20,24 to vanish. Their respective costs in
(1) are 5,5,6. The construction cannot meet these three equations.

## A general nonvanishing lemma

Let r≥1, 2r≤b, and let β_1,...,β_(2r) in E be linearly independent
over GF(2). Define ℓ_i(y)=Tr_(E/2)(β_i y). Let α_1,...,α_r be
arbitrary nonzero elements of F. Consider G equal to

    sum_(i=1)^r α_i ℓ_(2i−1)(y) ℓ_(2i)(y).                  (2)

plus an arbitrary field-valued function affine over GF(2). Constants in
the affine factors and normalization at zero are allowed. These affine
terms do not change the quadratic canonical coefficients. Higher-degree
summands are excluded: they can contribute to lower-weight canonical
coefficients and invalidate this argument. For G(0)=0, its norm reciprocal obeys

    deg U ≥ 2a+b−r−2.                                       (3)

To prove this, form the rows

    v_j=(β_1^(2^j),...,β_(2r)^(2^j)),   0≤j<b,

and the alternating form over F

    B(u,v)=sum_i α_i (u_(2i−1)v_(2i)+u_(2i)v_(2i−1)).

The form is nondegenerate: its matrix consists of r invertible two by
two blocks with off-diagonal entries α_i. Expanding (2) shows that the
coefficient at Y^(2^p+2^q), p<q, is exactly B(v_p,v_q). Terms with p=q
reduce to linearized exponents, including Y^(2^b)=Y, and cannot cancel
these quadratic coefficients.

Take the r+1 rows with consecutive indices b−r−1 through b−1. They
are independent over F. Indeed, a nontrivial dependence would give a
nonzero linearized polynomial of degree at most 2^r vanishing on all
2r independent elements β_i^(2^(b−r−1)). Its roots contain their
2^(2r)-element binary span, contradicting the polynomial root bound.

If all pairwise coefficients on these rows vanished, their span would
be an isotropic subspace of dimension r+1 in a nondegenerate alternating
space of dimension 2r. For any isotropic subspace W, W⊆W^⊥ and
dim W+dim W^⊥=2r, so its dimension is at most r. Consequently one pair
p<q survives. It has p≥b−r−1, and (1) gives

    deg U ≥ 2a+p−1 ≥ 2a+b−r−2.

This proves (3) for arbitrary field weights, without enumerating inputs.

## The complete two-product ansatz at b=5

At a=2,b=5, (3) with r=2 gives degree at least five. There is also no
escape by making the four factors dependent.

Allow an arbitrary field-valued affine summand and two arbitrarily
weighted products of binary affine forms. Let V be the binary span of
the linear parts of all four factors, and let d=dim V. If d=4 and both
product weights are nonzero, the preceding proof applies. If d≤3,
choose a binary basis β_1,...,β_d for V. The three Moore rows indexed
2,3,4 span F^d by the same root-bound argument. Vanishing of all three
coefficients at e=12,20,24 makes their pairwise alternating products
zero, and hence makes the entire alternating form zero. The quadratic
part then vanishes. A zero product weight only reduces the number of
effective factors and is included in this case.

Therefore any seed from this two-product ansatz with lifted degree at
most four is a field-valued affine function. The condition G(0)=0 makes
it binary linear. Its coefficient at Y^16 must also vanish, since that
linear exponent has cost five. Any nonzero binary-linear map E→F of
rank one has the form λ Tr_(E/2)(β y), with λ,β≠0, whose coefficient
at Y^16 is λ β^16≠0. The allowed map thus has rank at least two, or is
zero. Its fiber at one has at most 2^(5−2)=8 elements.

The full two-product ansatz therefore has at most **8/31 nonzero seed
success** at inverse degree four. This conclusion does not depend on
which Boolean flag is supplied. In particular it cannot realize the
18/31 success suggested by the union-of-two-flats support count.

## Scope, attacks, and bounded checks

The independence condition in (3) is material. Repeating one product
twice with equal weights cancels its quadratic part. With an added
affine term one can obtain G(y)=y, whose reciprocal has degree a−1.
The overlapping-factor argument above is a separate proof for the
two-product degree-four question, not an extension of (3) to dependent
factors.

Nor does (3) cover every vectorial quadratic. For example G(y)=y^3
has lifted reciprocal degree 2a−1, equal to three at a=2, regardless
of b. At b=5 this is below the two-product lower bound. It has only one
successful nonzero seed value, so it is not a positive high-success
construction. Diagonalizing an alternating matrix over E or F does not
show that its coordinates are independent *binary* linear forms. That
change of coefficient field would invalidate the stated ansatz.

The [finite replay](check_construction.py) uses the existing exact field
implementation and independently checks full seed values, canonical
coefficients, and additive ANF degrees of actual norm lifts. At b=5 it
checks all nonzero F=GF(1024) weights for representative rank-four,
rank-three and rank-two pairs, and includes a degree-five instance of
the proposed 18/31-success construction. The degree-five example only
shows sharpness of this obstruction in that fixture. At the same inverse
degree cap five, a Boolean norm mask achieves 20/31 success: 11 failed
seed fibers and 363 whole-field misses, compared with this weighted
example's 13 failed fibers and 429 misses. Both flags have degree four.
The baseline comes from all 1,024 admissible Boolean seeds in the
[finite comparison](finite.md), so this weighted example does not improve
the erasure optimum in that norm family. Additional named fixtures
check the r-pair coefficient identity and degree bound. Dependent-factor
and general-vectorial-quadratic controls expose the two invalid scope
extensions just described. [Recorded parameters and outputs](construction-results.json)

The result closes this bounded nonlinear reweighting attempt. The
possibility of a useful high-success seed with a different succinct
nonlinear support remains open. The principal fixed-linear-support
and global precision conclusions are recorded separately in
[spectrum.md](spectrum.md). No new verifier degree bound or P-versus-NP
conclusion is supplied here.
