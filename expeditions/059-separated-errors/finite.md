# Five-bit weighted norm seeds: the exact degree-four optimum

**Status:** exact finite computation with two different exhaustive exclusion
implementations and direct full-field witness checks. No Lean verification or
novelty claim. This resolves the first parameter gap isolated in Expedition 058.

For seed field E=GF(32), ambient field F=GF(1024), norm N(x)=x^33, and
joint Boolean degree cap four, the exact minimum number of missed nonzero
norm fibers is **17 out of 31**. The inverse alone has the same optimum.
Equivalently, the maximum number of successful nonzero seed values is 14.

A degree-five inverse with a degree-four flag misses only 11 fibers, by the
previous erasure certificate. Consequently the minimum joint degree at error
at most one half is exactly **five**, rather than four.

These are conclusions for norm-covariant inverses and norm-invariant flags,
and for arbitrary original words when their errors are charged by a complete
norm-fiber cover. They do not lower-bound the individual errors of an arbitrary
nonsymmetric word inside partly correct fibers. Averaging may enlarge those
actual errors while preserving their charged cover.

## Exact finite problem and why a flag costs nothing at this tier

Use the polynomial-basis encoding E=GF(2)[z]/(z^5+z^2+1), with integer labels
0 through 31. A seed G:E→E with G(0)=0 defines U(0)=0 and

    U(x)=G(N(x))/x   for x≠0.

The degree-four permitted canonical seed exponents are exactly

    A = {1,2,3,4,5,6,8,9,10,17,18}.

The only Boolean-valued seed at this inverse degree is zero. A nonzero
Boolean seed must retain a complete Frobenius orbit of exponents. The
possible positive orbits here are `(1,2,4,8,16)`, `(3,6,12,24,17)` and
`(5,10,20,9,18)`, each containing a forbidden position. The weighted
fourteen-success certificate therefore improves the zero-success Boolean
erasure baseline, although it does not reach half success.

This follows by applying the [058 spectrum identity](../058-weighted-norm/spectrum.md),
C(e)=2 wt₂(e)+v₂(e)−1, to every exponent 1 through 31. All eleven have
binary weight at most two. Hence G has ordinary Boolean degree at most two.
Choose a binary linear functional λ:E→GF(2) with λ(1)=1. Then

    Q(y)=λ(1+G(y))

has Q(0)=1 and seed degree at most two. Its lift Q∘N has degree at most four,
and Q(y)=0 wherever G(y)=1. Thus every admissible inverse seed has a
compatible flag with exactly the same joint error set. The joint constraint
cannot worsen the inverse optimum at this degree cap.

Allowing coefficients in F instead of E does not evade this finite problem:
the E-linear retraction fixing 1 from 058 preserves the allowed exponent
support and every old successful seed. Its whole-cover averaging argument
also reduces arbitrary original inverses to norm form without increasing
degree or losing correctness outside their charged cover.

## Cover enumeration, including extra inverse-only errors

Every pinned Boolean quadratic flag is its constant one plus any of the 15
nonconstant monomials of degree at most two. All 2^15=32,768 flags are
enumerated. Their support weights, including the origin, are:

| Weight | Pinned flags | Scalar orbits when weight ≤16 |
|---:|---:|---:|
| 8 | 155 | 5 |
| 12 | 5,208 | 168 |
| 16 | 18,259 | 589 |
| 20 | 8,680 | — |
| 24 | 465 | — |
| 32 | 1 | — |

Input multiplication y↦cy, c∈E*, preserves each allowed inverse exponent
and the flag degree. Each relevant flag orbit has 31 elements. No general
linear or affine change of coordinates is used to quotient the inverse search.
Such a change need not preserve the weighted exponent cap.

For a fixed flag Q, choose a set S of h zero-flag points that must all satisfy
G(y)=1. The coefficients c_e for e∈A solve the exact field system

    Σ_{e∈A} c_e y^e = 1     for every y∈S.

No restrictions are imposed at the other nonzero seed points. In particular,
inverse errors may lie outside the flag's support. This is the missing freedom
in 058's smaller search.

For h≥14, any usable flag must have weight at most 32−h≤18. The complete
flag census shows that the same weights 8,12,16 cover all three targets below.
For weight w, there are C(32−w,h) success subsets per scalar representative.
A seed with more than h successes necessarily supplies at least one such
subset, so exact infeasibility excludes all larger success sets as well.

| Required successes h | Candidate flag/subset incidences | Feasible incidences |
|---:|---:|---:|
| 16 | 4,491,904 | 0 |
| 15 | 9,151,616 | 0 |
| 14 | 16,388,640 | 1,330 |

These are **incidences**, not counts of distinct failure covers or distinct
seeds: the same seed or cover may occur with several flags. The first feasible
seed for each usable flag orbit is preserved. There are 173 such orbits,
comprising all five weight-eight and all 168 weight-twelve orbits; none of the
589 weight-sixteen orbits works at target 14.

## Two exhaustive exclusion implementations

[search_covers.cpp](search_covers.cpp) works directly over GF(32), with
polynomial multiplication reduced modulo 0x25. It recursively selects success
points and adds their equations to an echelon system with eleven unknown
field coefficients. An inconsistent prefix rejects exactly the binomial
number of its remaining completions. Once rank is eleven, the coefficient
vector is unique; the program evaluates it at every remaining zero-flag point
and counts the feasible completions exactly. Every orbit checks that rejected
plus feasible completions equals its full binomial count.

The degree-four target-16 run used 1,590,249 row additions, 52,024 contradictory
prefixes and 558,731 full-rank prefixes. Its [record](finite-cover-results.json)
is followed by the stronger [target-15 record](finite-cover-target15.json)
and the [target-14 positive record](finite-cover-target14.json).
The same elimination template also accepts sixteen known successful points
from 058's degree-five Boolean certificate, and rejects two equations assigning
different values to the same input. These controls are executed before the
search statistics are reset.

The separately written [verify_exhaustive.cpp](verify_exhaustive.cpp) expands
the eleven GF(32) coefficients into **55 GF(2) variables**, and each selected
seed point into five binary equations. It constructs scalar orbits in additive
coordinate order and explicitly tests every one of the 9,151,616 target-15
subsets, without the first program's prefix counting or full-rank completion
shortcut. All are infeasible. Its [record](exhaustive-binary-results.json)
breaks these down as 6,537,520, 2,604,672 and 9,424 subsets for flag weights
8,12,16 respectively, and records its positive and contradiction controls.

The two implementations share the mathematical reduction and field convention.
Their different equation representations and enumeration methods reduce common
implementation risk; they are not independent proof kernels or external
mathematical review. Finite computation remains explicitly finite evidence for
this fixed parameter problem.

## A degree-four optimum witness

At exponents A in the displayed order, take the coefficient vector

    (15,9,14,29,22,5,27,3,31,3,11).

Its complete seed table in label order 0,…,31 is

    (0,9,1,8,1,1,0,0,1,1,1,1,8,1,8,1,
     1,2,2,1,11,1,8,2,1,11,3,9,3,0,1,2).

It succeeds at labels

    {2,4,5,8,9,10,11,13,15,16,19,21,24,30}.

Writing ℓ_m(y) for the parity of the bitwise intersection m&y, the theory
branch derived and the witness checker independently evaluated the compact form

    1+G(y) = (1+ℓ_14(y))(1+ℓ_22(y))
             + 3 ℓ_7(y)ℓ_16(y) + 9 ℓ_5(y)ℓ_25(y).

The field weights 1,3,9 are binary linearly independent. The three product
supports each have eight points, their three pairwise intersections each have
two, and the triple intersection is empty. Their union has 18 points including
zero, explaining the 17 nonzero misses. The first product is a compatible
pinned Boolean flag Q of weight eight. This factorization explains the
positive certificate; the exhaustive searches supply the optimality exclusion.

The [Python replay](search_verify.py) independently uses polynomial-basis
multiplication, finds the subfield embedding root 314 in
F=GF(2)[z]/(z^10+z^3+1), evaluates U and P at **all 1,024 ambient inputs**, and
computes their additive-cube ANF degrees by Möbius transformation. Both degrees
are exactly four. Exactly 561=33×17 nonzero ambient addresses fail jointly.
This is 17/31 of the nonzero inputs; the origin is correct.

All 173 preserved degree-four witnesses pass this full-field check. The
alternative flag obtained from λ(z)=z&1 also passes. The same replay checks the
058 degree-five erasure certificate: inverse degree five, flag degree four,
11 missed fibers and 363=33×11 failed ambient addresses.
[Complete witness results](finite-witness-results.json)

## Reproduction and limitations

Recorded local tools: GCC g++ 14.2.0 (Debian 14.2.0-19), Python 3.12.16.
No elapsed-time or hardware claim is used. From the repository root:

```bash
g++ -std=c++17 -O3 -Wall -Wextra -Werror -pedantic expeditions/059-separated-errors/search_covers.cpp -o /tmp/pvsnp059-search
/tmp/pvsnp059-search > /tmp/pvsnp059-target16.json
/tmp/pvsnp059-search 0 15 > /tmp/pvsnp059-target15.json
/tmp/pvsnp059-search 0 14 > /tmp/pvsnp059-target14.json
cmp /tmp/pvsnp059-target16.json expeditions/059-separated-errors/finite-cover-results.json
cmp /tmp/pvsnp059-target15.json expeditions/059-separated-errors/finite-cover-target15.json
cmp /tmp/pvsnp059-target14.json expeditions/059-separated-errors/finite-cover-target14.json
python expeditions/059-separated-errors/search_verify.py > /tmp/pvsnp059-witness.json
python -O expeditions/059-separated-errors/search_verify.py > /tmp/pvsnp059-witness-optimized.json
cmp /tmp/pvsnp059-witness.json /tmp/pvsnp059-witness-optimized.json
cmp /tmp/pvsnp059-witness.json expeditions/059-separated-errors/finite-witness-results.json
```

The ordinary and optimized Python outputs agree. No removable Python assertions
carry mathematical checks. The independent binary exhaustive checker is
reproduced by the command recorded in its source and the expedition log.

The result closes the first five-bit half-error gap. It supplies no formula
for larger seed dimensions, no unrestricted actual-error bound, no improvement
to the full verifier, and no P-versus-NP consequence. The asymptotic region
from 058 remains open. The surviving three-product construction is useful
because it distinguishes the refuted two-product ansatz from all quadratic
seeds without pretending to achieve the desired half-error precision.
