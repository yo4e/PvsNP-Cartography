# Exact controls for output span, product count, and padding

**Status:** finite exact computation, together with explicitly sampled attacks.
The general arguments are in [theory.md](theory.md). These controls do not
replace those arguments, constitute Lean verification, or establish novelty.

The experiment tests a proposed scaling mechanism from 059. Keeping its three
affine-flat components preserves the error geometry, but the low reciprocal
degree does not survive coordinate padding. A separate known trace/norm
quadratic family shows why this obstruction must retain its construction
restrictions: a scalar nonflat seed can have a better degree than the original
fixed-split flat benchmark.

Two standalone programs are retained:

* [experiment.py](experiment.py) performs canonical interpolation, exact field
  linear algebra, output-annihilator checks, bounded exhaustive enumeration,
  sampled product attacks, and selected actual norm lifts. Its complete output
  is [experimental-results.json](experimental-results.json).
* [verify_lifts.py](verify_lifts.py) was written separately and imports no code
  or spectral-cost implementation from the first program. It evaluates actual
  ambient-field inverse and flag words and computes their additive ANF degrees.
  Its complete output is [lift-results.json](lift-results.json).

Both programs use only the Python standard library. They share the mathematical
question and some field conventions. Separate implementations provide a check
against implementation mistakes; they are not independent proof kernels or
external mathematical review.

## Definitions used in the records

The input field is E=GF(2^b), the ambient field is F=GF(2^(ab)), and
N(x)=x^((2^(ab)−1)/(2^b−1)). All seeds satisfy G(0)=0. A reciprocal lift is
U(0)=0 and U(x)=G(N(x))/x away from zero. The weighted canonical cost is

    C_a(G) = max_(c_e != 0) [a wt_2(e)+v_2(e)−1].

The [058 spectrum identity](../058-weighted-norm/spectrum.md) identifies this
with the lift's Boolean degree. In the actual-lift checks, degree is instead
measured directly by a Möbius transform on the entire ambient Boolean cube.

Throughout the records, the output rank is

    r = dim_GF(2) span {G(y):y in E}.

It is the dimension of the binary **linear span** of the attained values. It is
not the logarithm of the image cardinality. A seed is successful at a nonzero
value y when G(y)=1. Each failed seed value denotes an entire norm fiber. For
initially nonsymmetric words, the theory requires a charged complete-fiber
cover and interprets rank after the norm-form reduction; these experiments do
not optimize partially correct fibers.

## 1. Coordinate padding and exact amplitude optimization

For every b=5,…,10, use the same six coordinate masks

    (14,22,7,16,5,25),       l_m(y)=parity(m & y),

on the first five binary coordinates, and define

    A=(1+l_14)(1+l_22),       B=l_7 l_16,       C=l_5 l_25,
    R=A+alpha B+beta C,      G=1+R.

The first amplitude is fixed to one by R(0)=1. The padding has binary output
rank three whenever 1,alpha,beta are binary-linearly independent. The residual
support is the union of the three flats, with exactly 18·2^(b−5) points,
including zero. Its density remains 9/16. There are 14·2^(b−5) successful
seed values and 18·2^(b−5)−1 failed nonzero seed values.

The amplitude optimization fixes these six masks and permits **every independent
pair alpha,beta in E=GF(2^b)**. It does not enumerate arbitrary ambient-field
amplitude pairs or vary the input orientation. For each proposed degree cap,
every forbidden canonical coefficient gives a linear equation in alpha,beta
over E. Gaussian elimination describes the entire solution set. If its
dimension is one, all field parameters are checked for binary independence;
if it is zero, the unique pair is checked; if it is two, an independent pair
is supplied. Thus the recorded minima are exact for this fixed layout and
coefficient field, rather than a random search over amplitudes.

| b | Seed modulus, integer | Original weights 1,3,9: inverse degree | Minimum over independent E-amplitudes | Attaining weights |
|---:|---:|---:|---:|---|
| 5 | 37 | 4 | 4 | 1, 3, 9 |
| 6 | 67 | 7 | 6 | 1, 28, 2 |
| 7 | 131 | 8 | 7 | 1, 51, 2 |
| 8 | 283 | 9 | 8 | 1, 7, 2 |
| 9 | 515 | 10 | 9 | 1, 19, 2 |
| 10 | 1033 | 11 | 10 | 1, 202, 2 |

All entries use a=2. Each actual seed table has Boolean degree two and output
rank three. Full multiplicative interpolation of the truth table agrees with
the separately expanded canonical product polynomial. Every excluded degree
cap, system rank, and reason for rejection is recorded in the JSON.

The isolated scalar flat component has reciprocal cost b+1. The rank-sensitive
projection theorem therefore forces cost at least b−1 for any realization of
this three-independent-amplitude flat geometry. This general obstruction comes
from [theory.md](theory.md), while the table gives exact fixed-layout values.
The unchanged support density already exceeds one half; reweighting with
independent amplitudes preserves that density.

### Actual ambient lifts

The primary program evaluates the original and optimized seeds at all ambient
inputs for b=5 and b=6, then computes both inverse and flag ANFs. The supplied
flag is A composed with the norm.

| Seed and amplitude choice | Ambient size | Ambient modulus | Inverse degree | Flag degree | Joint failed nonzero addresses |
|---|---:|---:|---:|---:|---:|
| b=5, original | 1,024 | 1033 | 4 | 4 | 561 |
| b=5, optimized | 1,024 | 1033 | 4 | 4 | 561 |
| b=6, original | 4,096 | 4105 | 7 | 4 | 2,275 |
| b=6, optimized | 4,096 | 4105 | 6 | 4 | 2,275 |

The b=5 original and optimum are the same seed; the two records correspond to
the two parameter choices in the common checker. A norm fiber has size 33 at
b=5 and 65 at b=6, giving 561=17·33 and 2,275=35·65.

The independent checker replays the **original weights** at b=5 and b=6. It
finds inverse degrees four and seven, respectively, and the same error counts.
At b=6 it uses a different ambient modulus, **4179**, with embedding root 197;
the primary program uses modulus 4105. At b=5 both use modulus 1033 and root
314. The independent three-flat routine measures inverse degree and errors;
the flag-degree and optimized-weight entries in the table are from the primary
program's full-cube checks.

## 2. Projection and output-annihilator controls

The proposed bound is

    C_a(lambda G) <= C_a(G)+min(r,b)−1,

for a nonzero binary-linear projection lambda G. Both programs enumerate all
**4,096** pinned maps GF(4)→GF(16), allowing arbitrary ambient-field values at
the three nonzero seed points. This is exhaustive for this one input/output
field pair. The output-rank histogram is:

| Output-span dimension | Pinned maps |
|---:|---:|
| 0 | 1 |
| 1 | 105 |
| 2 | 1,470 |
| 3 | 2,520 |

The primary program tests all fifteen nonzero output functionals for each map:
**61,440** functional checks, of which **53,760** have nonzero projected seeds.
All satisfy the bound. Its coefficient recurrence controls cover **12,014**
active orbit positions, including the additional ambient fixtures described
below. Short Frobenius orbits are treated with their actual periods.

The independent program evaluates the corresponding actual inverse words on
all sixteen ambient inputs and checks the same 53,760 nonzero projections.
Its degree-loss histogram is 20,160 losses of −1, 33,420 of zero, and 180 of
one. Among these it counts **28,672** nonzero projections fixing one; every
old inverse success is retained and the associated flag has degree at most
one above the original inverse degree. One attaining loss-one example is
G=(0,1,6,7), functional mask 1: its output rank is two, inverse degree one,
and projected inverse degree two.

The ambient-rank boundary is explicit. The exhaustive fixture already contains
rank-three maps on a two-bit seed field. The primary checker additionally
tests two GF(8)→GF(64) maps with output ranks five and six against every
nonzero output functional.

### Sampled larger actual-field controls

The independent program uses random seed **60017** to construct **328**
GF(8)→GF(64) samples: 256 unrestricted table samples and 72 samples drawn from
chosen output subspaces. Their actual output-rank counts are

    rank 1:12,  rank 2:13,  rank 3:12,
    rank 4:26,  rank 5:118, rank 6:147.

All **19,817** nonzero projections satisfy the degree bound when the actual
inverse words are evaluated on the full 64-input ambient cube. The degree-loss
histogram is 1,041 losses of −2, 8,072 of −1, and 10,704 of zero. Its **10,059**
counted nonzero projections fixing one preserve successes and pass the flag
degree control. These are sampled maps, not an exhaustive census of maps on
three seed bits. Seed modulus 11 is embedded in ambient modulus 67 with root
14.

## 3. Sharpness from linearized vanishers

For every 2≤b≤8 and every 1≤r≤b, the primary program chooses representative
kernels W of dimension b−r, constructs their subspace vanishers, and scales
the image to contain one. There are **63** kernel fixtures in total. These
include coordinate kernels and their nonzero field-multiplier images; they
are not an enumeration of all subspaces.

Each complete seed table verifies the kernel, output rank, origin pin, and
binary linearity. Its full canonical interpolation matches the constructed
vanisher polynomial. The low-output-coordinate projection is nonzero because
the image contains one. At both a=2 and a=3 the exact costs are

    C_a(G)=a+b−r−1,       C_a(lambda G)=a+b−2.

The observed loss is exactly r−1 in every fixture. This checks the sharpness
family in the theory at every rank through the tested dimensions. It is not
a high-precision approximation construction: the number of successes in
these linearized examples is only 2^(b−r).

## 4. Sampled attacks on dependent quadratic products

Using random seed **6002026**, the primary program builds **960** product
fixtures. They allow arbitrary binary affine summands, affine binary factors,
overlapping and repeated forms, equal or dependent amplitudes, and amplitudes
outside the seed field in the designated ambient cases. Zero amplitudes are
dropped from the effective product count.

The parameter configurations use seed dimensions b=2,…,8 with coefficients
in the seed field and a∈{2,3}, plus b=2,…,5 with coefficients in the actual
ambient field GF(2^(ab)). Product-count choices are the distinct members of
{1,2,3,4,5,b+1}. Every sampled seed is evaluated at every seed input, and its
expanded canonical polynomial is checked pointwise. **44** fixtures also
receive full independent multiplicative interpolation.

Of the 960 fixtures:

* **736** have nonzero quadratic parts and satisfy the stated product-count
  lower bound;
* **224** collapse to affine functions;
* **841** have dependent factor families;
* **496** have dependent amplitude families.

The dependency counts overlap and must not be added as disjoint categories.
These are deterministic reproducible samples, not a classification of all
weighted quadratic products.

Three concrete scope attacks remain visible:

1. **Quadratic cancellation.** Two equal weighted copies of the same binary
   product cancel. Adding Y leaves inverse cost one at a=2,b=5, below the
   unguarded two-product bound five. The nonzero-quadratic hypothesis is
   essential.
2. **Dependent flat amplitudes.** The independent checker gives two parallel
   codimension-two flats equal amplitudes. Their sum is a hyperplane indicator.
   At a=3,b=3 the actual inverse degree is four, below the false
   amplitude-independence-free flat bound five. This attacks the flat-component
   corollary, not the correctly guarded quadratic-product theorem.
3. **Field-valued factors.** G(Y)=Y^3=Y·Y^2 has actual inverse degree three at
   a=2,b=5. Calling this a single product of binary-valued factors would falsely
   predict degree at least six. The factor codomain restriction is material.

## 5. The prefix/gap minimum

For every b=2,…,12, a∈{2,3,4}, and 1≤s≤b, the primary program enumerates every
exponent at least 2^b−2^(b−s), completes its actual Frobenius orbit, and
computes that orbit's largest weighted cost. The resulting minimum equals

    a(s−1)−2 + min_(1<=t<=b−s+1) [a t+ceil((b−s+1)/t)].

This is **231 parameter cases** and **24,531 exponent checks**, with parameter
multiplicity included in the latter count. Every case records an attaining
exponent. The endpoint s=b is included. This bounded enumeration checks the
integer optimization used in the written precision argument; it does not
establish its universal quantifiers by itself.

## 6. Known norm–trace quadratic sharpness family

The primary checker evaluates

    G(y)=Tr_(GF(2^h)/GF(2))(c y^(2^h+1)),      b=2h,

for h=1,…,4 and every nonzero c in the embedded GF(2^h): **26 cases** in total.
This is the known family discussed and sourced in [theory.md](theory.md).

For each case it recovers the complete canonical polynomial, checks Boolean
degree two and output rank one, computes polar rank 2h, and explicitly
reconstructs h binary products plus an affine summand using symplectic
elimination. The reconstructed expression is evaluated at every seed point.
At a=2 and a=3 its canonical inverse cost is 2a+h−2, attaining the product
bound. The following a=2 values apply to every tested nonzero trace weight:

| h | b | Binary products | Successful nonzero seed values | Missed nonzero seed values | Inverse cost | Joint cost with the natural flag |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 3 | 0 | 3 | 4 |
| 2 | 4 | 2 | 10 | 5 | 4 | 4 |
| 3 | 6 | 3 | 36 | 27 | 5 | 5 |
| 4 | 8 | 4 | 136 | 119 | 6 | 6 |

The cost columns use the canonical spectrum identity; all ambient cubes for
these 26 cases are not separately enumerated. The h=1 row retains the
extra-degree exact-zero-flag endpoint. The family demonstrates sharpness and
a nonflat alternative, without establishing novelty or an unrestricted optimum.

## Field encodings and reproducibility

Integer field labels are polynomial-basis bit strings. The integer modulus
encodes its binary coefficients; for example 37 encodes z^5+z^2+1. The primary
program checks the full multiplicative generator cycle, compares table and
polynomial multiplication, and verifies the embeddings it uses.

| Field bits | Primary modulus | Primary multiplicative generator |
|---:|---:|---:|
| 2 | 7 | 2 |
| 3 | 11 | 2 |
| 4 | 19 | 2 |
| 5 | 37 | 2 |
| 6 | 67 | 2 |
| 7 | 131 | 2 |
| 8 | 283 | 3 |
| 9 | 515 | 7 |
| 10 | 1033 | 2 |
| 12 | 4105 | 3 |
| 15 | 32771 | 2 |

The independent checker uses raw polynomial-basis arithmetic. Before using
an ambient quotient it checks the reciprocal of every nonzero element. Its
ambient moduli are 19, 67, 1033, **4179** for the separate twelve-bit padding
fixture, and **529** for the nine-bit dependent-amplitude guard. The last two
encode z^12+z^6+z^4+z+1 and z^9+z^4+1, respectively.

From the repository root:

```bash
python expeditions/060-spectral-support/experiment.py > /tmp/pvsnp060-experiment-normal.json
python -O expeditions/060-spectral-support/experiment.py > /tmp/pvsnp060-experiment-optimized.json
cmp /tmp/pvsnp060-experiment-normal.json /tmp/pvsnp060-experiment-optimized.json
cmp /tmp/pvsnp060-experiment-normal.json expeditions/060-spectral-support/experimental-results.json
python expeditions/060-spectral-support/verify_lifts.py > /tmp/pvsnp060-lifts-normal.json
python -O expeditions/060-spectral-support/verify_lifts.py > /tmp/pvsnp060-lifts-optimized.json
cmp /tmp/pvsnp060-lifts-normal.json /tmp/pvsnp060-lifts-optimized.json
cmp /tmp/pvsnp060-lifts-normal.json expeditions/060-spectral-support/lift-results.json
```

Both programs completed in ordinary and optimized Python with exit zero,
empty stderr, and byte-identical normal/optimized/archived outputs. Their
guards use explicit `require` functions rather than removable assertions.
The archived result SHA-256 values are:

* `experimental-results.json`:
  `bdf40cba6b2f5626af8dcc148677156a1a8688b0096567639ff3b0bb7362980a`.
* `lift-results.json`:
  `f0fee1eda0d40f3dd7b1e19b782a8df64fcfde74caa7aa8504812e730eaec452`.

The general output-span and product-count claims rely on their written proofs.
The amplitude minima here concern one fixed layout over the stated seed
fields. Larger-map product tests are sampled, and the trace/norm family is an
explicit construction. None of these controls supplies a general actual-error
bound for nonsymmetric words, a new full-verifier construction, or a P-versus-NP
conclusion.
