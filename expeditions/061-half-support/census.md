# Exact half-support census on three, four and five bits

Status: an exact finite computation with an explicit counting reduction.
The [program](census.cpp) and [stored output](census-results.json) determine
the full supported quadratic subcode for every half-sized allowed set in
dimensions 3, 4 and 5. The five-bit result is obtained by affine incidence
counting; it does not visit all 300,540,195 allowed sets containing zero.
The all-dimension classification is a separate [written argument](geometry.md).

The finite result supports the proposed distinction: every subcode of rank
at least four with at most half support lies in a common affine hyperplane
in the tested dimensions. Rank three has exactly two nonhyperplane affine
orbits, called **triangle** and **cross** below. This is a classification of
the finite support geometry, with no field-spectrum restriction imposed.

## Quantity counted

Let `V = GF(2)^b`, `N = 2^b`, and let `U` be an allowed set of size `N/2`.
Define

\[
 L(U)=\{f\in\operatorname{RM}(2,b):\operatorname{supp}f\subseteq U\},
 \qquad S(U)=\bigcup_{f\in L(U)}\operatorname{supp}f.
\]

The reported rank is `dim_GF(2) L(U)`. It is the dimension of a binary
linear space of functions, not a logarithm of a set of output values and
not the dimension of the input support. The program records both input
affine dimensions separately. The affine dimension of the empty support
is represented by `-1`.

There is a function in `L(U)` with `f(0)=1` exactly when `0` belongs to
`S(U)`. This is stronger than the required condition `0 in U`. The census
records both counts. It also records whether `S(U)=U`, the scalar weight
multiplicities, and the number of nonzero affine functions in the code.
Each stratum has a concrete allowed set and a coefficient basis, with an
empty basis for the zero-code control.

For an arbitrary subcode `C` with support of size at most `N/2`, choose a
half-sized `U` containing its support. Then `C` is contained in `L(U)`.
Thus an exclusion for all `L(U)` of dimension at least four also excludes
an arbitrary rank-at-least-four subcode. This enlargement is used only
for support geometry. No coordinate normalization is asserted to preserve
a weighted univariate spectrum.

## Complete finite coverage without all half-sets

The program first constructs every scalar quadratic as its actual `N`-bit
truth table. The coefficient basis consists of the constant, the `b`
coordinates, and the square-free quadratic monomials. There are respectively
128, 2,048 and 65,536 functions. Distinct coefficient vectors are checked
to give distinct functions.

The resulting scalar weight distributions are:

| b | Weight distribution, including the zero function |
|---:|---|
| 3 | `0:1, 2:28, 4:70, 6:28, 8:1` |
| 4 | `0:1, 4:140, 6:448, 8:870, 10:448, 12:140, 16:1` |
| 5 | `0:1, 8:620, 12:13888, 16:36518, 20:13888, 24:620, 32:1` |

Write `q=N/4`. Every nonzero supported word has weight `q`, `3q/2`, or
`2q`, with the middle weight absent at `b=3`. At each point of `S(U)`,
exactly half of the elements of a nonzero `L(U)` take value one. Hence,
for `d=dim L(U)>0`,

\[
 \sum_{0\ne f\in L(U)}\operatorname{wt}(f)
   =2^{d-1}|S(U)|\leq 2^d q.
\]

If no word has weight `q` and `d>=2`, the left side is at least
`(2^d-1)3q/2`, which is larger than `2^d q`. Therefore a code without
a minimum-weight word has dimension at most one. The computation checks
the weight-sum identity for each examined allowed set; this elementary
inequality supplies the coverage split.

### Sets whose code contains a minimum word

Fix one codimension-two linear flat `F` through zero, specifically the
first `q` integer labels. Its indicator is quadratic. Enumerate every
half-set containing `F` and solve for `L(U)`.

The affine group is transitive on all minimum supports. For finite
coverage, this fact is also checked directly: the program generates
the supports of products of two affine forms with independent linear
parts and compares the resulting set with every scalar word of weight
`q`. The sets agree exactly, with sizes 28, 140 and 620.

Let `K` be one of the reported strata. Its defining quantities are
invariant under invertible affine changes of input. Let `H_K` count the
examined `U` containing the fixed `F` in this stratum, let `M` be the
total number of minimum supports, and let `m_K` be the number of
minimum words in its code. Counting pairs `(U,F')` with `F'` a minimum
support contained in `U` gives

\[
 \#\{U\text{ in }K\}=\frac{M H_K}{m_K}.
\]

Every division is exact integer arithmetic and is checked for zero
remainder. The denominator counts **all** minimum words of `L(U)`,
including words that vanish at zero. This avoids confusing an origin pin
with an affine-invariant property.

### Codes with no minimum word

Only dimension one remains. If its unique nonzero word has weight
`3N/8`, normalize that word to `x1*x2 + x3*x4` and enumerate its
half-sized supersets. The program checks the orbit premise by generating
all sums of two products of four independent affine forms and comparing
the image set with all scalar words of weight `3N/8`. The orbit has
448 members at `b=4` and 13,888 at `b=5`.

Keep just the supersets whose full supported code has no minimum word.
Their code then has exactly one nonzero word, so multiplication by the
scalar orbit size counts every such allowed set once. At `b=5`, 3,120
of the 4,845 supersets survive, giving 43,330,560 allowed sets before
imposing the origin condition.

If the unique word has weight `N/2`, it is the allowed set itself.
The program examines every balanced scalar quadratic directly and keeps
only those whose full supported code has no minimum word. There are
27,776 survivors at `b=5`, and none at `b=3,4`.

Every remaining allowed set has zero supported code. Its count is the
complement in `binomial(N,N/2)`. Such an allowed set has affine dimension
`b`: a half-sized set of affine dimension `b-1` would be a hyperplane,
whose nonzero affine indicator would belong to its code.

### Recovering the origin conditions

For an affine-invariant stratum containing `A_K` allowed sets, translation
symmetry makes all input points have equal incidence. Double-counting
point memberships gives

\[
 \#\{U\text{ in }K:0\in U\}=A_K/2,
 \qquad
 \#\{U\text{ in }K:0\in S(U)\}=A_K |S(U)|/N.
\]

The second set is already contained in the first. Their difference counts
allowed sets through zero for which no supported quadratic is one there.
These are exact incidence identities, not probabilistic estimates.

## Exact counts

The full rank distributions for allowed sets containing zero are:

| b | Rank 0 | Rank 1 | Rank 2 | Rank 3 | Rank 4 | Rank 5 | Total |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 0 | 0 | 35 | 0 | 0 | 35 |
| 4 | 0 | 0 | 0 | 6,420 | 15 | 0 | 6,435 |
| 5 | 98,882,560 | 172,919,488 | 28,123,200 | 606,980 | 7,936 | 31 | 300,540,195 |

At five bits there are twelve strata. `n8,n12,n16` are nonzero scalar
word multiplicities. The last column counts the sets for which at least
one supported quadratic satisfies `f(0)=1`.

| Rank | Support size | Affine dimension of `S` | `(n8,n12,n16)` | Allowed sets with `0 in U` | Of these, `0 in S` |
|---:|---:|---:|---|---:|---:|
| 0 | 0 | −1 | `(0,0,0)` | 98,882,560 | 0 |
| 1 | 8 | 3 | `(1,0,0)` | 151,240,320 | 75,620,160 |
| 1 | 12 | 5 | `(0,1,0)` | 21,665,280 | 16,248,960 |
| 1 | 16 | 5 | `(0,0,1)` | 13,888 | 13,888 |
| 2 | 12 | 4 | `(3,0,0)` | 17,290,560 | 12,967,920 |
| 2 | 14 | 5 | `(2,1,0)` | 9,999,360 | 8,749,440 |
| 2 | 16 | 5 | `(1,2,0)` | 833,280 | 833,280 |
| 3 | 14 | 4 | `(7,0,0)` | 446,400 | 390,600 |
| 3 | 16 | 5 | `(5,2,0)` | 156,240 | 156,240 |
| 3 | 16 | 5 | `(6,0,1)` | 4,340 | 4,340 |
| 4 | 15 | 4 | `(15,0,0)` | 7,936 | 7,440 |
| 5 | 16 | 4 | `(30,0,1)` | 31 | 31 |

Here `S=U` exactly in the rows with `|S|=16`. The allowed set has affine
dimension five in every row except the final row, where it is itself a
hyperplane. In particular, a common hyperplane for the actual support
does not require the larger allowed set to lie in that hyperplane.

The analogous distinction is already visible at four bits. There are
960 allowed sets through zero with rank three and a seven-point union
inside a hyperplane; only 840 of those unions contain zero. There are
5,040 cross supports, 420 triangle supports, and 15 hyperplanes, each
with union equal to the allowed eight-point set. At three bits the
35 allowed sets split into seven affine hyperplanes and 28 triangle
supports; every union equals its allowed set.

## The two rank-three exceptions

The program constructs the full affine support orbits of

\[
 T=\langle x_1x_2,x_1x_3,x_2x_3\rangle,
 \qquad
 X=\langle x_1x_2,x_3x_4,x_1x_3\rangle.
\]

The triangle support in three active coordinates consists of the four
vertices with at least two coordinates equal to one. These four vertices
are affinely independent. Extra variables are unused. The cross has four
active coordinates. In both cases the union has size `N/2` and full affine
dimension `b`. Triangle has six minimum words and one balanced quadratic;
cross has five minimum words and two words of weight `3N/8`.

| b | Triangle supports, all origins | Triangle supports containing zero | Cross supports, all origins | Cross supports containing zero |
|---:|---:|---:|---:|---:|
| 3 | 56 | 28 | 0 | 0 |
| 4 | 840 | 420 | 10,080 | 5,040 |
| 5 | 8,680 | 4,340 | 312,480 | 156,240 |

For each generated orbit member, the program recomputes its entire
supported subcode and checks rank three and the expected profile.
The distinct orbit cardinalities equal the complete census counts of
their respective strata. No additional nonhyperplane stratum of rank
at least three occurs. Thus affine equivalence is established here by
explicit orbit coverage, rather than by treating equal weight profiles
as sufficient invariants.

For a rank-three subcode with nonhyperplane support, enlarging to a
half-sized allowed set cannot raise the supported-code rank to four:
the finite census would then put that whole code in a hyperplane.
Consequently the original code equals the supported code of its allowed
set and is one of these two exceptions. Both exceptions use the entire
half-set; there is no smaller-support nonhyperplane exception in the
tested dimensions.

The high-rank hyperplane cases agree with the star forms. At `b=5`,
rank three can have a fourteen-point union and rank four a fifteen-point
union; the full code on a sixteen-point hyperplane has rank five.
The census concerns the **full** code `L(U)`, so it does not separately
list every smaller subcode of the code on a hyperplane.

## Scope of the executed checks

| b | Supersets of fixed minimum support | Supersets of fixed middle-weight support | Balanced scalar supports examined | Direct allowed sets through zero |
|---:|---:|---:|---:|---:|
| 3 | 15 | 0 | 70 | 35 |
| 4 | 495 | 45 | 870 | 6,435 |
| 5 | 735,471 | 4,845 | 36,518 | 0 |

These are counts of examination steps in different branches. They need
not be disjoint sets. The three primary five-bit branches contain
776,834 examinations; the affine orbit checks are additional work.

For each examined `U`, binary elimination of evaluation equations outside
`U` constructs a basis for the complete kernel. Its rank, vanishing
conditions, scalar weights and union/weight identity are checked using
explicit exceptions, not removable assertions.

An independent finite characterization filters all scalar truth tables
by actual support containment. Its cardinality and union must match the
kernel calculation. This comparison is run on all 35 and 6,435 directly
enumerated allowed sets at three and four bits. At five bits it is run
on 102 deterministic controls: 90 minimum-anchor cases at enumeration
indices divisible by 8,192, and one representative of each of the twelve
strata. The latter include a concrete zero-code control. These 102 checks
are controls, not a second exhaustive five-bit census.

The complete reduced and direct stratum counts, including both origin
incidences, agree at three and four bits. The five-bit result relies on
the stated incidence reduction and the checked scalar orbits. It is
finite evidence only for `b<=5`; the program establishes no assertion
for an untested dimension and no optimal weighted-spectrum degree.

## Reproduction and recorded execution

From the repository root, with C++20 and a compiler supporting the standard
bit operations:

```bash
g++ -std=c++20 -O2 -Wall -Wextra -Wpedantic \
  expeditions/061-half-support/census.cpp -o /tmp/pvsnp061-census
/tmp/pvsnp061-census > /tmp/pvsnp061-census.json
cmp /tmp/pvsnp061-census.json expeditions/061-half-support/census-results.json
g++ -std=c++20 -O0 -Wall -Wextra -Wpedantic \
  expeditions/061-half-support/census.cpp -o /tmp/pvsnp061-census-o0
/tmp/pvsnp061-census-o0 > /tmp/pvsnp061-census-o0.json
cmp /tmp/pvsnp061-census-o0.json expeditions/061-half-support/census-results.json
```

The recorded compiler was `g++ (Debian 14.2.0-19) 14.2.0`. Both builds
completed without compiler diagnostics. Both executions returned zero,
had empty stderr, and emitted byte-identical JSON. Observed local elapsed
times were 2.950 seconds at `-O2` and 21.359 seconds at `-O0`; these are
execution metadata, not a guaranteed resource bound. Each run was subject
to a 60-second timeout. No floating-point arithmetic is used in the census.

The stored output SHA-256 is
`fdeee518aabdf0f3aa94c6863f079e660c9d86f5e335c0fec86401905ecf69dd`.
