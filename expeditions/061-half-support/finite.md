# Finite checks for the unrestricted range and its boundary

The [quadratic census](census.md) computes the full supported subcode for
each allowed half-set by finite incidence counting. The two standard-library
Python checks here ask different questions. Their checks raise exceptions
under ordinary Python and under `-O`. They have no repository dependencies.
The [all-size argument](spectrum.md) is separate.

## A cubic test of the affine argument

[check_cubic.py](check_cubic.py) builds all 1,395 linear three-spaces of
the binary six-cube by taking spans of independent triples and deduplicating.
Their translates yield all 11,160 affine three-flats. These are exactly
the minimum supports of RM(3,6).

It suffices to normalize a pair of distinct minimum supports by the
intersection dimension t of their translation spaces and whether the
flats themselves meet. Translate a point of the first to zero, choose a
basis of the common direction, extend separately to both directions,
and then complete the basis of the ambient space. In the disjoint case
the displacement is outside the sum of the two directions. It may be
chosen as the last extra basis vector, absorbing any term in the sum
by the choice of points. In the intersecting case use a common origin.
This proves completeness of the six ordered-pair representatives.
At t=0 disjointness is impossible and at t=3 intersection would mean
equality.

Each row scans all 11,160 third flats. The filter requires independence
of the three indicators and union size at most 16. The checker measures
union span, word weights, and for exceptional candidates the common
periods and absence of any additional independent minimum word on the
union. The [record](check_cubic-results.json) gives these counts.

| t | Disjoint | Contained in a 4-flat | Triangle profile | Cross profile |
|---:|:---:|---:|---:|---:|
| 0 | no | 0 | 0 | 0 |
| 1 | no | 0 | 0 | 27 |
| 1 | yes | 0 | 0 | 0 |
| 2 | no | 27 | 36 | 432 |
| 2 | yes | 0 | 4 | 0 |
| 3 | yes | 28 | 0 | 0 |

The counts are per representative, with repeated subcodes possible.
The two exceptional profiles have span dimension five and respectively
four and two common translations including zero. They test consequences
of the normal forms. Identifying profiles by these invariants alone
would not prove affine equivalence. Coverage of all rank-three subcodes
within this budget uses the minimum-word generation argument.
No field-compatible coordinate change is inferred from this test.

## Top coefficients and actual degrees

[check_spectrum.py](check_spectrum.py) works with polynomial-basis fields.
It verifies a multiplicative generator covers every nonzero residue.
The modulus and generator for each field are in
[check_spectrum-results.json](check_spectrum-results.json).
The integer modulus is a bit mask of polynomial coefficients.

For each feasible triangle and cross with 3 ≤ b ≤ 8 and 2 ≤ d < b,
it samples 12 invertible coordinate systems with affine offsets using
Python random seed 612020. The resulting 432 tests use multiplicative
interpolation of the three indicators on the original field. For weight-d
exponents using the final d+1 positions, the coefficient matrix has
column rank three in every test. Thus on each sampled layout no
nonzero field combination kills the whole window, even on scalar
extension. This calculation never expands a Moore determinant. These
layouts are sampled and need no pin for the coefficient test.

For a=2 and b=2 through 8 the same script independently forms the full
ambient truth tables of the flat construction for every s=1 through b−1,
and of the single-orbit trace construction at s=1. It works inside the
ambient field directly. Every fiber size and the origin are checked.
Ordinary polynomial multiplication tests the correctness of xU(x)=1,
and additive Möbius transforms measure both inverse and flag degrees.
There are 28 flat cases and seven trace cases. The table gives the
s=1 comparison only.

| b | Flat degree | Single-orbit inverse degree | Single-orbit flag degree | Single-orbit seed successes out of 2^b−1 |
|---:|---:|---:|---:|---:|
| 2 | 2 | 3 | 4 | 3 |
| 3 | 3 | 4 | 4 | 4 |
| 4 | 4 | 4 | 4 | 10 |
| 5 | 5 | 5 | 4 | 16 |
| 6 | 6 | 5 | 4 | 36 |
| 7 | 7 | 6 | 4 | 64 |
| 8 | 8 | 6 | 4 | 136 |

At b=6, s=2 the flat inverse and flag degrees are 7 and 4 with 975
joint misses. At the same split and s=1, the quadratic has degrees 5
and 4 with 1,755 misses. Both use all 4,096 ambient addresses.
These checks verify the witnesses. Optimality uses the written lower
bound. At b=7,8 this table makes no claim to exclude a better construction
of higher seed degree.

## Reproduction

From this directory run the following in a fresh scratch location for
the outputs, using the paths below or replacing them with unused paths.

```bash
python check_cubic.py > /tmp/061-cubic.json
python -O check_cubic.py > /tmp/061-cubic-opt.json
cmp /tmp/061-cubic.json check_cubic-results.json
cmp /tmp/061-cubic-opt.json check_cubic-results.json
python check_spectrum.py > /tmp/061-spectrum.json
python -O check_spectrum.py > /tmp/061-spectrum-opt.json
cmp /tmp/061-spectrum.json check_spectrum-results.json
cmp /tmp/061-spectrum-opt.json check_spectrum-results.json
```

The C++20 census has separate [reproduction instructions](census.md).
No result relies on floating-point estimates.
