# Current checkpoint — candidate degree 17 at thirteen bits

January 1, 2027 JST, evening · [Expedition 070](../expeditions/070-descent/conclusion.md).

At a=4, b=13, s=2, with full nonzero norm-fiber charges, the
candidate minimum is **17** for the pinned reciprocal and for the
joint maximum with a zero flag. The [upper check](../expeditions/070-descent/upper.txt)
charges 2015 of 8191 fibers, with reciprocal degree 17 and flag
degree 12. The [five-component restriction](../expeditions/070-descent/descent.md)
forces zero flats, excluded by the [smallest-span](../expeditions/070-descent/hyperplane.md)
and [two-slice](../expeditions/070-descent/full.md) arguments.

For b=2a+3+s the candidate common minimum a(s+2)+1 covers a≥4
at s=2 and, with [additional arguments](../expeditions/070-descent/frontier.md),
a≥8 at even s≥4. Next compare 18 and 19 at (3,13,4), where
the surviving minimum spans are 10, 11 and 12 with value rank ≤4.
Internal deductions only. [Attack](../attacks/070-descent-attack-01.md)
· [Checks](../expeditions/070-descent/log.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).

# Previous checkpoint — candidate equality 13 at eleven bits

January 1, 2027 JST · [Expedition 069](../expeditions/069-ten-space/conclusion.md).

At a=3, b=11, s=2 with complete norm fibers and nonzero error ≤1/4,
the proposed minimum degrees for the pinned reciprocal and for the
joint reciprocal and flag are both **13**. This uses the reductions
in 058 and 066–068 and the strict binary low-weight classification.

* [Flat bounds](../expeditions/069-ten-space/seven.md) force at least
  48, 105 and 222 points in dimensions seven, eight and nine.
* [Projection cuts](../expeditions/069-ten-space/cuts.md) exclude
  weights 128, 240 and 264. At 256 the [two halves](../expeditions/069-ten-space/opposite.md)
  force a quadratic cover with an empty five-flat.
* The [upper control](../expeditions/069-ten-space/upper.txt) charges
  495 of 2047 nonzero fibers. [Checks and limitations](../expeditions/069-ten-space/log.md).
  This is an internal candidate, without formal or independent certification.

**Next on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).**
For a=4, b=13, s=2 the comparison is 16 versus 17. Use the
[separate rank estimate](../expeditions/069-ten-space/extension.md)
and test where a projection of weight ≤1056 could fit. Spans 12
and 13 remain. The eleven-bit conclusion does not decide these.

# Previous checkpoint — one minimum-span branch

December 30, 2026 JST · [Expedition 068](../expeditions/068-projections/conclusion.md).
For a=3, b=11, s=2 the common minimum for inverse and joint error
on whole nonzero norm fibers remains **12 or 13**. At 12 the choice
of a minimum-span residual forces a ten-dimensional support span
and a largest internal empty four-flat.

The prior full-span alternative would have [output dimension at most
four](../expeditions/068-projections/rank.md), while a sparse quartic
with the required degree pair [needs at least five](../expeditions/068-projections/quartic.md).
This is an internal candidate with a [finite census](../expeditions/068-projections/census.md)
and the binary low-weight classification as dependencies.

**Next on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).**
Work on the [ten-space cubic](../expeditions/068-projections/frontier.md).
The lightest nonzero binary projection has weight 128, 240, 256
or 264. Try the small slack at 128 and 240 first. The [moment pairs](../expeditions/068-projections/pairs.md)
are distinct on all 64 labels. Use the [eight-point profiles](../expeditions/068-projections/weight-eight.md)
when the selected four-direction has independent products.

# Previous checkpoint — 63 nonempty slices in both cases

December 29, 2026 JST. [Expedition 067](../expeditions/067-two-factors/conclusion.md)
at a=3, s=2, b=11. Nonzero error ≤1/4 charged on complete norm
fibers, with a union for joint error. The inverse and joint minima
agree because the trace supplies the flag at 12 and the old control
works at 13. **Which of 12 and 13 is optimal remains open.**

Assume cost 12, minimize the support span, and take a largest empty
flat in that span. The remaining possibilities are (10,4) and (11,5)
for the two dimensions. Each has six label bits. A fixed solution
needs binary moment rank ≥4. After fixing the empty flat and pin,
the respective linear families have dimensions 92 and 381 over
GF(2¹¹). Prescribing compatible moments on a label basis leaves
50 and 309 before imposing sparsity.

**Next on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).**
[Classify weight eight](../expeditions/067-two-factors/frontier.md)
on a four-flat with independent products and compare affine offsets.
[The linear tests](../expeditions/067-two-factors/moments.md)
alone do not constrain these choices sufficiently.
[Session](../logs/2026-12-29-two-factors.md) ·
[Attack](../attacks/067-two-factors-attack-01.md) ·
[Counterexample](../graveyard/067-two-factors.md). Internal
candidate, novelty unknown. No new formal verification, independent
certification, general compiler converse or P versus NP result.

# Previous checkpoint — inverse and flag agree through the next split

December 28, 2026 JST session. [Expedition 066](../expeditions/066-maximal-flats/conclusion.md)
uses m=b−s, s≥1, L=a(s+2). Charge complete norm fibers at nonzero
error ≤2^(−s), taking the union for the joint objective.

| Parameters | Inverse alone | Joint |
|---|---:|---:|
| m=2a+1, a≥2, either a=2 or odd s | L−1 | L−1 |
| m=2a+1, a≥3, even s | L | L |
| m=2a+2, a≥3 | L | L |
| m=2a+3, a≥3, odd s | L | L |
| m=2a+3, a≥3, even s | L or L+1 | L or L+1 |

[Moments across the slices](../expeditions/066-maximal-flats/deep-cuts.md)
of a largest empty affine flat and the [cubic case](../expeditions/066-maximal-flats/small.md)
give the inverse lower bound L for a≥3 at all m≥2a+2 and at m=2a+1 with even s.
The [quadratic lift](../expeditions/066-maximal-flats/construction.md)
improves on the flat cost for every m≥2a+2 in this range.

**Next on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).**
At a=3, s=2, b=11, [test a ten-dimensional support span](../expeditions/066-maximal-flats/frontier.md)
at cost 12, then consider full span. A witness must be nonbinary and
have at least one of 84 specified exponents. A degree-13 example
uses 496 of 512 positions. The full verifier, the general converse
and the machine image remain open. Internal deductions and finite
checks, novelty unknown. [Session](../logs/2026-12-28-maximal-flats.md)
· [Attack](../attacks/066-maximal-flats-attack-01.md).

# Previous checkpoint — the joint degree at the first norm split

December 27, 2026 JST. [Expedition 065](../expeditions/065-slice-gap/conclusion.md)
finds the following joint minimum for the inverse and Boolean flag.
Take a≥2, s≥1, b=s+2a+1, L=a(s+2), and charge complete norm
fibers at nonzero error ≤2^(−s).

| Parameters | Inverse alone | Joint |
|---|---:|---:|
| Odd s or a=2 | L−1 | L−1 |
| Even s and a≥3 | L−1 or L | L |

The new joint exclusion combines a [slice gap](../expeditions/065-slice-gap/gap.md)
with a [change of flag at equality](../expeditions/065-slice-gap/endpoint.md).
At a=3 and even s the [eight-space argument](../expeditions/065-slice-gap/seven.md)
excludes the 51-term construction even for the inverse alone.

**Next on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).**
At a=3, s=2, b=9, decide whether the inverse alone attains 11.
Any witness requires full span, 106–128 positions including zero
and 48–80 per half. Try the [column and cut constraints](../expeditions/065-slice-gap/frontier.md)
on partial subfield lines. The full verifier, general converse and
machine-image problems remain open. Internal arguments and finite
checks, novelty unknown. [Session](../logs/2026-12-27-slice-gap.md)
· [Attack](../attacks/065-slice-gap-attack-01.md).

# Previous checkpoint — every dimension for a=2 at b=s+5

December 26, 2026 JST. [Expedition 064](../expeditions/064-erasure-curve/conclusion.md)
gives minimum binary degree **2b−7** for both the inverse alone
and the joint pair for all b≥7, s=b−5. Charge complete norm fibers
at nonzero error ≤2^(−s). Even s saves one degree over the Boolean
optimum. The [five-erasure construction](../expeditions/064-erasure-curve/five.md)
has 31 charged positions including zero. This support size is
optimal only under the [specified block and flag restrictions](../expeditions/064-erasure-curve/block-obstruction.md).
The [curve argument](../expeditions/064-erasure-curve/count.md)
applies from b=22, and [finite checks](../expeditions/064-erasure-curve/finite.md)
cover 7 through 33. The earlier subfield restriction is removed.

Next test a=3, s=2, b=9 at cost 11 and budget 128. On a fixed
eight-space, use the [51-term basis](../expeditions/064-erasure-curve/space.md)
and avoid [single-slope blocks of dimension three or more](../expeditions/064-erasure-curve/obstruction.md).
No reduction of all supports to eight-spaces is known here.
Even precision for a≥3 and the full verifier, general converse
and machine-image goals in [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
remain open. Internal written arguments and finite evidence,
novelty unknown. [Session](../logs/2026-12-26-erasure-curve.md)
· [Attack](../attacks/064-erasure-curve-attack-01.md).

# Previous checkpoint — field-valued gain at even precision

December 25, 2026 JST. [Expedition 063](../expeditions/063-flat-flag/conclusion.md)
settles the first even case left by 062. At a=s=2, b=7 with complete
norm fibers and error ≤1/4 on nonzero inputs, the unrestricted inverse
and joint degree minima are **seven**. The Boolean minimum remains eight.
The 16-point averaged flag is necessary at degree seven. Its support is
a four-space. One inverse residual has 28 points with union 31 including
zero, giving 3,870 joint misses on 16,383 nonzero inputs. No optimality
claim for these miss counts.

[Interpolation on nine blocks](../expeditions/063-flat-flag/discovery.md)
and [five finite bases](../expeditions/063-flat-flag/finite.md) give
both minima **2b−7** for a=2, s=b−5 and b in {7,9,11,13,15}.
[Subfield transport](../expeditions/063-flat-flag/transport.md) extends
the conclusion to every positive multiple of any of those b. For even s
this separates the field-valued and Boolean optima. For odd s use 062
for the whole boundary. [Flag classification](../expeditions/063-flat-flag/flags.md)
· [Scope](../expeditions/063-flat-flag/barrier-audit.md)
· [Session](../logs/2026-12-25-flat-flag.md).

Next derive a uniform existence criterion for the simultaneous block
erasures over odd b, or isolate an obstruction to this construction.
The first uncovered odd b at a=2 is 17. The even-s boundary at a≥3,
the full 055 verifier bound, general converse and machine-image problem
retain their previous status. Internal deductions and finite witnesses,
novelty unknown. No new Lean or independent external review.
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) stays open.

# Previous checkpoint — parity at the first open norm split

December 22 night, completed December 23, 2026 JST. [Expedition 062](../expeditions/062-odd-top/conclusion.md) studies a≥2 and b=s+2a+1 under complete norm-fiber covers with nonzero error at most 2^(−s). For every odd s both the inverse and joint minimum equal a(s+2)−1. For even s the flat cost a(s+2) is optimal for Boolean seeds and for all outputs through binary seed degree s+1. Each unrestricted even-s minimum is still one of these two costs. [Exact scopes and converse](../expeditions/062-odd-top/parity.md)

The [moment calculation](../expeditions/062-odd-top/power-sums.md) places every Boolean gain for s≥2 strictly below twice the minimum Reed–Muller weight. A containing-space interpolation then forces alternating rank s−1. [Construction](../expeditions/062-odd-top/scalar.md) · [Known rank formula and count](../expeditions/062-odd-top/source-audit.md) · [Wider restricted range](../expeditions/062-odd-top/wider.md)

At a=2,b=8,s=3 the predicted 595 supports match the rank-two census. At a=s=2,b=7 the cap-seven Boolean minimum is 36 against budget 32. [Finite controls](../expeditions/062-odd-top/finite.md). Next test the degree-four vector-valued case there with a potentially different cubic flag. [Period and support restrictions](../expeditions/062-odd-top/geometry.md) · [Quadratic flags](../expeditions/062-odd-top/quadratic.md)

Internal deductions, novelty unknown. No new formal verification, independent external review, full verifier bound or machine-image result. [Session record](../logs/2026-12-22-odd-top.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

# Previous checkpoint — a sharp uniform range for norm-cover optimality

December 20, 2026 JST. [Expedition 061](../expeditions/061-half-support/conclusion.md) gives D ≥ as+min(b−s,2a)−1 for the pinned inverse on complete norm-fiber covers at nonzero error at most 2^(−s), a,b≥2 and 1≤s<b. Both inverse-only and joint minima are as+b−s−1 whenever b−s≤2a. At s=1,b=2a+2 the known nested norm gives the exact smaller minimum 3a−1. At half error the optimum for seed degree at most two is min(a+b−2,2a+ceil(b/2)−2), without any product count restriction. [Derivation](../expeditions/061-half-support/spectrum.md)

Any gain below the flat construction using seed degree at most s+1 requires Boolean output. A binary Reed–Muller subcode supported on at most twice the ambient Reed–Muller minimum distance must fit inside a codimension-(d−1) flat for dimension at least four, where d is the order of the ambient code. The two rank-three exceptions still have costly top coefficients in any orientation. [Support lemma](../expeditions/061-half-support/twice-minimum.md) · [Census and checks](../expeditions/061-half-support/finite.md)

At a=v,b=v³,s=v² and v≥3 the inverse lower bound rises to v³+2v−1. The full 055 bound, general converse and machine-image question retain their previous status. Next resolve the one-degree gap at b−s=2a+1 for s≥2, keeping the scalar and higher-degree cases distinct. These are internally reviewed deductions with novelty unknown. No new Lean or external acceptance. [Session record](../logs/2026-12-20-half-support.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

# Previous checkpoint — output rank and the cost of dependent quadratic products

December 16 scheduled night, freshly approved and executed December 17, 2026 JST. [Expedition 060](../expeditions/060-spectral-support/conclusion.md) closes the fixed-three-product scaling route from 059. For a nonzero quadratic norm seed represented by t weighted products of binary-affine forms plus an arbitrary affine correction, inverse degree satisfies D≥max(2a−1,2a+b−t−2). Factors and amplitudes may be dependent. At a=2,D=4 this requires t≥b−2, so three products cannot retain degree four beyond b=5. The known norm-trace quadratic family attains the bound with b=2h,t=h,D=2a+h−2; it is an older nested-norm construction, not a new upper bound.

A second general deduction uses output-span rank r and rho=min(r,b): every nonzero Boolean projection has inverse cost at most D+rho−1. The loss r−1 is sharp for every 1≤r≤b. A codimension-h affine-flat scalar component therefore forces D≥(a−1)h+b−rho, including arbitrarily overlapping flat indicators when amplitudes are independent. A precision-sensitive cyclic-gap bound also forces output rank to grow when approaching the remaining lower frontier. All statements retain the norm/complete-cover hypotheses, measure rank after averaging, and distinguish inverse degree from the possible extra flag degree at the top endpoint. [Proofs and sharpness](../expeditions/060-spectral-support/theory.md)

Two implementations check all 4,096 pinned GF(4)→GF(16) maps and their 53,760 nonzero Boolean projections; one measures actual ambient ANFs without the weighted spectrum formula. Bounded controls include 960 sampled product representations, 63 representative sharp-rank fixtures, exact leading-gap minima, the known norm-trace family, and fixed-layout weight optimizations. Padding the 059 diagram to b=6 keeps support density 9/16 but raises original-weight inverse degree from four to seven; the best independent seed-field weights for that layout reach six. No next-field global optimum is claimed. [Finite evidence](../expeditions/060-spectral-support/finite.md) · [Sources and scope](../expeditions/060-spectral-support/source-audit.md)

Park fixed-product padding. Next seek a growing-product or higher-degree family with controlled support and spectrum, testing whether it merely refactors the known norm construction. Missing-hypothesis counterexamples are preserved in [graveyard 060](../graveyard/060-spectral-support-shortcuts.md). Novelty remains unknown; no new Lean verification or external review is claimed. The 055 full-proof bound, general O(d+log k) converse, machine-image realization, and P-vs-NP question keep their earlier status. [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) stays open. [Session record](../logs/2026-12-16-spectral-support.md)

# Previous checkpoint — exact optimum with separate inverse and flag errors

December 12, 2026 JST approved session. [Expedition 059](../expeditions/059-separated-errors/conclusion.md) closes the first gap from 058. For a=2,b=5 and common degree cap four, inverse-only and joint norm-cover approximants have exactly 17 missed nonzero fibers out of 31: maximum success is 14. Thus nonzero-input error at most one half requires degree five. The previous Boolean degree-five pair attains 11 misses; no unrestricted degree-five optimum is claimed.

A general projection lemma supplies a zero flag of degree at most a floor((D+1)/a) with no extra inverse errors. For every fixed complete norm cover, inverse-only and joint feasibility therefore coincide unless D is congruent to a−1 modulo a. Exact inversion shows that the exceptional extra degree can be necessary. [Written proof and quantifiers](../expeditions/059-separated-errors/theory-free-flag.md)

Two distinct exhaustive implementations reject all 9,151,616 flag-indexed 15-point success subsets, covering all 762 relevant scalar flag orbits. An independent polynomial-basis replay evaluates 173 attaining witnesses on all 1,024 ambient addresses and confirms degree four and 561 actual misses. A three-product residual explains one witness: three eight-point affine-flat supports have pairwise intersections two and empty triple intersection, giving 18 residual points including zero. [Finite scope and evidence](../expeditions/059-separated-errors/finite.md) · [Geometry and a refuted classification shortcut](../expeditions/059-separated-errors/theory-geometry.md)

These are exact finite computational conclusions plus a written general reduction, with novelty unknown; no new Lean verification or external mathematical review is claimed. Arbitrary original words are covered only when their charged allowance is a complete union of norm fibers. Park the five-bit degree-four half-error route. Next study how dependent affine-flat products can cancel expensive coefficients without making their failure union too large, aiming for a dimension-independent tradeoff or a succinct better family. The growing-parameter region a<b−s−1, the 055 full-proof bound, the general O(d+log k) converse and machine-image realization retain their previous status. [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) · [Session record](../logs/2026-12-12-separated-errors.md)

# Previous checkpoint — when arbitrary norm-fiber errors cannot lower degree

December 11, 2026 JST. [Expedition 058](../expeditions/058-weighted-norm/conclusion.md) extends the norm family to arbitrary wrong field values. For k=ab, a,b≥2, its exact spectral cost is max[a wt(e)+ν_2(e)−1]. On every prescribed codimension-s seed failure subspace, the minimum reciprocal degree is still (a−1)s+b−1. With freely chosen full norm-fiber covers of nonzero density at most 2^(−s), the joint inverse/zero-flag degree is at least as+min(a,b−s−1), and the old erasure construction is globally optimal when a≥b−s−1. Here 1≤s<b. Weighted averaging extends the cover bounds to initially nonsymmetric words, while actual error density alone remains insufficient. [Proof](../expeditions/058-weighted-norm/spectrum.md)

Binary projection can increase the lifted inverse degree by b−1; E-linear projection preserves it. Exact small-seed comparisons give only low-success weighted improvements in the tested grid. At a=2,b=5,s=1, bounds leave joint degree four or five. All quadratic flags fail to support degree-four inverse errors entirely within their own supports. Smaller flag supports with additional inverse-only errors remain untested. A separate all-size Moore-row argument excludes the proposed two-product seed at degree four, including overlapping factors. [Finite scopes](../expeditions/058-weighted-norm/finite.md) · [Construction obstruction](../expeditions/058-weighted-norm/construction.md)

Park fixed-subspace reweighting and that two-product ansatz. Next study different succinct failure geometry in the region a<b−s−1, preserving distinct inverse and flag errors. The 055 full-proof bound, general O(d+log k) converse and machine-image question retain their previous status. [Replay and internal review](../expeditions/058-weighted-norm/log.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

# Previous checkpoint — the cost of using few multiplicative cosets

December 9, 2026 JST. [Expedition 057](../expeditions/057-coset-obstruction/conclusion.md) proves that a joint degree-D reciprocal and pinned zero flag whose complete error cover consists of t multiplicative cosets of density at most 2^(−s) must satisfy log2 t≥s(floor((k−1)/D)−1). Polynomially many cosets at s=floor(sqrt(k)) force D≥ceil(k/2) eventually. An inverse alone inherits the bound at one extra flag degree. Actual error density of a nonsymmetric word cannot substitute for full cover density. [Proof and distribution scope](../expeditions/057-coset-obstruction/obstruction.md)

For k=2h and H=GF(2^h)*, the exact joint minimum is 2^(2h−D−2)+1 cosets for h≤D≤2h−2. A new GF(256), degree-four pair has 75 actual misses, below the global erasure minimum 85. A norm-subspace family has exact degree (a−1)s+b−1 at k=ab and error below 2^(−s), with 2^(b−s)−1 cosets described by s traces. It realizes O(k^(3/4)) degree at square-root precision but does not improve 056's leading degree constant. [Exact frontiers](../expeditions/057-coset-obstruction/finite.md) · [Norm construction](../expeditions/057-coset-obstruction/construction.md)

Park small unions as a route to square-root degree. Next test weighted corrections on succinct large unions, keeping the zero flag and spectrum costs explicit. The 055 full-proof bound, general O(d+log k) converse and machine-image question retain their previous status. [Replay and attacks](../expeditions/057-coset-obstruction/log.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

# Previous checkpoint — reciprocal density and freedom at wrong addresses

December 7 approval, completed December 8, 2026 JST. On k-bit fields, a polynomial returning either the true inverse or zero with at most a 2^(-s) fraction of nonzero misses needs degree at least s−3+ceil(2√(k−s+1)). At first nonzero degree in square and consecutive-product dimensions its best success fraction tends to one half. Varying trace-mask spacings yields a constructive leading constant √2 in place of 2 in the O(√(ks)) degree certificate. [Expedition 056](../expeditions/056-reciprocal-density/conclusion.md)

At k=9,D=7, requiring erasures costs 13 failures out of 511 nonzero inputs; a general approximate inverse and zero flag together need exactly 10. A pinned unrestricted reciprocal yields a zero flag at one extra degree without enlarging the failure set. The [two-coset test](../expeditions/056-reciprocal-density/two-cosets.md) produces a degree-six GF(256) pair with ten misses, beating the erasure lower bound of eleven. Test small unions at intermediate degrees next. The full 055 bound, the general O(d+log k) converse and the machine-image question keep their previous status. [Joint criterion](../expeditions/056-reciprocal-density/joint.md) · [Execution notes](../expeditions/056-reciprocal-density/log.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

# Previous checkpoint — full aligned-chain tuple and the cost of witness choice

December 6 approval, completed December 7, 2026 JST. [Expedition 055](../expeditions/055-quotient-recursion/conclusion.md) supplies the B descendants and completes the shared proof tuple on the aligned derivative chain. At the square-root source scale, one prescribed nearest witness admits O(k^(3/4) log k) degree at the Delta_d raw failure allowance, with canonical decoding. For that same source guess and budget, the worst prescribed nearest witness costs (1/2+o(1))k by 053. The construction groups cubic products and selector division into five carry states. It also permits [deterministic mask selection](../expeditions/055-quotient-recursion/derandomization.md) for this explicit family.

[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remains open for O(d+log k) degree and for general structured instances. The next experiment is to bound the degree of whole-symbol inversion at the high success probability required here, or find a lower-cost full construction. Machine-image realization remains separate. [Finite review](../expeditions/055-quotient-recursion/log.md) · [Research log](../logs/2026-12-07-quotient-recursion.md)

# Previous checkpoint — canonical roots and an aligned A tree

December 5, 2026 JST. [Expedition 054](../expeditions/054-raw-lift/conclusion.md) follows the chosen product-prefix witness of the derivative chain. At the square-root source-degree scale, both root words and the actual outer gate rows admit O(k^(3/4)) degree with total charged error at most Delta_d. With a public flag-aligned order, the entire shared A tree admits O(k^(3/4) log k) degree at the same charged scale. Formal differentiation handles the B root on the vanishing fiber. These are internal deductions with six finite controls.

For this aligned family the next unresolved rows are B descendants. Start with the [two-factor product carries](../expeditions/054-raw-lift/first-carry.md) and test larger translated flat products. For arbitrary shared raw solutions the [gate bound](../expeditions/054-raw-lift/gate-completion.md) suffices up to polynomial loss. [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) stays open for the general O(d+log k) target, with counting-time and machine-image requirements intact. [Session log](../logs/2026-12-05-canonical-lift.md)

# Previous checkpoint — a shared approximate proof and the price of prescribing its witness

December 4, 2026 JST. [Expedition 053](../expeditions/053-root-distance/conclusion.md) advances [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7414265353). An explicit construction now achieves positive actual error below the NO gap with a noncodeword A and one shared continuation on the affine derivative chain. It also separates the degree cost of a prescribed destination from the still-open existential question.

For each satisfying source witness w and degree D, interpolation on one centered Hamming ball gives V/N ≤ L·Pr[Bin(k,1/2)>D], L the public literal count per seed. All supplied A bits agree with its canonical honest codeword on the ball. Weighting addresses by their actual reads accounts for clamps and aliases. When source approximation error Δ_d is positive and d=o(k), degree k/2+O(sqrt(k(d+log k))) suffices for loss one. The dense coefficient count is of order 2^k at the exhibited degree.

At t=floor(sqrt(m)), d=t+b+1 on the chain, the known original perfect degree is at least m and k=m+O(log m). The construction gives degree ≤k/2+O(k^(3/4))<m and 0<V/N≤Δ_d<τ. For one explicit guess q_t, exactly H·2^(H−1) witnesses are nearest, with H=2^(m−t−1). If decoding to a specified nearest w is required, the maximum over w of the minimum feasible full-proof degree, divided by k, tends to one half. The fraction of reachable w below k/2−(1+η)sqrt(k t ln(2)/2) tends to zero for every fixed η>0. The lower bound permits all admissible extensions; it cannot be applied to a proof allowed to choose any witness. [Combined proof](../expeditions/053-root-distance/shared-lift.md) · [Nearest-witness count](../expeditions/053-root-distance/attack-nearest.md)

Next investigate an algebraically simple chosen witness and its shared continuation, or prove an obstruction covering every possible decoded witness. A general O(d+log k) lift, matching the necessary cost from 052, and realization inside a fixed machine-reduction image are open.

The [implementation](https://github.com/yo4e/PvsNP-Cartography/commit/5234369eb9df5f493f33b98ced71fce85f607884), 22 changed files and three inherited dependencies matched immutable readback. Four finite suites passed separately in normal and optimized mode locally and on the retrieved files. The information-set construction and generalized covering-radius endpoint have primary-source predecessors. [Verification](../expeditions/053-root-distance/execution-evidence.md) · [Prior work](../expeditions/053-root-distance/source-audit.md) · [Session log](../logs/2026-12-04-prescribed-witness-degree.md)

# Previous checkpoint — a necessary degree factor and genuinely approximate roots

December 3, 2026 JST, one freshly approved nightly session.
[Expedition 052](../expeditions/052-noncanonical-repair/conclusion.md) reaches
a scoped milestone within [Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40),
which remains **open**. General polynomial-loss O(d+log k) robust repair,
a matching factor-three upper construction, and realization inside one
particular machine reduction remain unproved.

The explicit structured fixed-XOR source family forces three disjoint
r-variable products and a four-clause graph y=a+abc. With m>=3r,
L=6rm+9r-5, b=ceil(log2 L), J=2^b, it has

    r_* >= 3r,
    Delta_d = 2^(-3r)/J  for r+b <= d < 3r.

The minimum covers every candidate and every satisfying witness, including
arbitrary free padding. A parity argument on every active-coordinate fiber
supplies the lower bound; replacing only y by a attains it. All reads have
the required fixed-XOR form and polynomial public description.

For the unchanged 050 compiler, positive loss C(k), d=r+b, and
C(k)Delta_d<tau, any full shared tuple with V/N<=C(k)Delta_d must have

    D >= 3r-max(0,log2(2 C(k) kappa_A/(rho_A J))),
    rho_A=1-K_A/N.

With polynomial C and m=q r ceil(log2(r+1)), any fixed q>=3, this is
D>=3d-O(log k) at d=Theta(k/log k). It covers all A/B/raw/gate/pin
choices through the inherited 051 rounding. It constrains a converse
uniform over the structured-template interface; syntactic validity does
not prove membership in the image of a particular machine reduction.

A separate affine derivative chain has positive superpolynomially small
low-degree approximation error while every exact source/full proof has
degree at least m. Consequently exact O(d+log k) repair is impossible
there. Below its exact degree, any full tuple with V/N<tau must supply an
A root outside RS_A. Merely selecting a different codeword cannot suffice.

A positive subcase is also explicit: meet/join closure of SAT yields a
type-only exact solution of degree at most b and a perfect full proof
at Phi(b)=O(log k). Horn/dual-Horn and type-renamed versions qualify.
General translation or affine/majority closure does not justify the same
orbit averaging step.

[Implementation dd338a4d](https://github.com/yo4e/PvsNP-Cartography/commit/dd338a4dc13611f17a479fa1bd8eca85b6847777)
and all 24 changed files passed immutable text/Git-blob comparison, with
matching parent/tree and main. Four programs passed normal and optimized
Python locally and again from retrieved bytes: 16 final recorded runs,
all with zero exits, empty stderr and archived-output equality.
The actual source clauses, derivative-chain active models, closure facts
and whole-source ANFs have separate finite scopes; no full recursive
proof-tuple enumeration is claimed.
[Execution evidence](../expeditions/052-noncanonical-repair/execution-evidence.md).

A small-case padding counterexample is retained: Delta_6=0 at r=1,m=3,J=32,
despite a named pair distance 1/256. Outputs now distinguish pair distance
from the theorem's valid Delta interval. The attack and graveyard also
preserve the failed exact-repair and even-orbit shortcuts.

Next: a genuinely non-codeword A construction with one shared continuation
and polynomial actual-failure loss, paying a leading degree factor at least
three in a uniform-template theorem; alternatively a stronger all-proof
obstruction or a machine-image realization. The affine chain is a concrete
diagnostic family. Keep the full coefficient and counting costs visible.
Issue #40's [progress comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7380024627) and replacement body were
re-fetched and matched. Issues #8/#15 remain unchanged. No write blocker,
new Lean/CI acceptance, independent external review, novelty, optimality or
complexity-class separation is claimed. This checkpoint does not authorize
another session.

# Previous checkpoint — degree rigidity and approximate-source boundaries

December 2, 2026 JST, one freshly approved nightly session.
[Expedition 051](../expeditions/051-degree-rigidity/conclusion.md) reaches
a scoped milestone within [Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40),
which remains **open**. The polynomial-loss robust converse is neither
proved nor refuted.

For the fixed 050 compiler, write
`eta_D=ceil((N-K_A+1)/2^(D+1))/N`. Translation-stable RS distance upgrades
the earlier arbitrary-proof rounding to exact source degree:

    D < r_* => V_D/N >= max(2^(-min(3D,k)), min(tau,eta_D/kappa_A)).

Here r_* minimizes over all satisfying source assignments; V_D minimizes
over all shared degree-D raw/gate/pin tuples. The source condition cannot
be replaced by hardness of one witness or by D<d_*. Below the displayed
threshold, rounding yields an actual satisfying degree-D source witness.
The RS bound is not asserted optimal.

For J source types, define `t(0)=0`, `t(d)=3d-2` for d>=1, and
`theta_d=2^(-min(t(d),ell1))/(3J)`. The three fixed-type literals are
translates of the same Boolean function. Their sharper product degree
and an injective per-type error charge show that an approximation below
theta_d is already satisfying. The existing exact extension gives zero
full-proof failures there, with its unchanged field-valued degree bound.
At d of order k/log k this source threshold is subexponentially small;
it supplies no nonzero inverse-polynomial-error converse.

For any fixed admissible A codeword with nonsatisfying source restriction,
every B, auxiliary, gate and pin continuation has
`V/N>3/[4(1+kappa_B)]` for the single-B-read source residual. The
off-H reciprocal has low raw Boolean degree but is far from the B code.
This is a fixed-A obstruction, not a lower bound on the minimum over A.
Because its floor exceeds the established tau gap, a lift reaching
tau/2 from a nonsatisfying candidate must allow A to change.

[Implementation d6d5f21e](https://github.com/yo4e/PvsNP-Cartography/commit/d6d5f21e493cb5c15367ded9cb663a55c6cf2852)
and all 21 changed files passed immutable text/Git-blob readback, with
matching tree and parent. Three exact suites passed ordinary and optimized
Python locally and from the independently fetched source, for 12
stored-output-equal runs. The GF(8) control covers its full RS/affine
scope; the source control retains all witnesses/padding in its small
systems; the GF(16) residual control has smaller field slack and runs no
recursive verifier. [Execution evidence](../expeditions/051-degree-rigidity/execution-evidence.md)
and [internal attack](../attacks/051-degree-rigidity.md) keep these limits explicit.

Next: a globally shared, noncanonical A-root construction above theta_d
with an explicit degree function, polynomial loss and charged counting
cost, or an obstruction covering every satisfying witness and every
allowed root. B-only repairs below the fixed-root floor, isolated
singleton pins outside the source shape, and larger affine fixtures are
parked. The BV14 exact-source interface remains prior art. Issue #40's
[progress comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7347602781)
and updated body were re-fetched and matched. Issues #8/#15 are unchanged.
No write blocker or unapplied research patch remains. No new Lean/CI,
external acceptance, novelty or complexity separation is claimed.
This checkpoint does not authorize another session.

# Previous checkpoint — uniform recursive degree and actual failure

November 29, 2026 freshly approved night, begun at 23:37 JST and completed
November 30 JST. [Expedition 050](../expeditions/050-uniform-recursive-degree/conclusion.md)
completes [Issue #39](https://github.com/yo4e/PvsNP-Cartography/issues/39).

A public envelope per recursive path shape supplies auxiliary directions
legal at every node simultaneously, using an O_a(k)-bit ambient extension
and polynomial preparation. Fixed prefixes and a live-token invariant make
actual points and frozen parameters affine. A joint formal-parameter
q-adic induction preserves honest raw seed degree exactly, at arbitrary
fixed-a depth and through mixed row/column branches, with physical aliases
and normalized query maps intact.

A fixed-prefix linearized Lagrange leaf circuit computes the exact original
RS predicate on every supplied word. Its honest intermediate gates have
degree at most max(1,r+a), with only a public constant inverse and no seeded
reordering. This specific compiler is essential: a legal node-dependent
RR auxiliary rule raises a linear root's honest row degree from 1 to 4
although both low vanishers remain fixed.

For the exact padded source relation, let r_* minimize satisfying assignment
degree and d_* minimize full perfectly satisfying proof-row degree. The
written bridge is

    r_* <= d_* <= max(c_sel+3r_*,1+r_*)+max(1,a_A,a_B).

For the actual raw clause-failure objective V_d and assignment approximation
distance Delta_d, a separate arbitrary-proof rounding argument gives

    V_d/N >= min(tau, Delta_d/L),

with tau=3/[4*(1+t_A*kappa_A+t_B*kappa_B)],
L=(N/|H0|)*kappa_A, and kappa_i=(2K_ai)^hi. V/N is the sum of clause
failure probabilities; uniform-clause averaging divides by the actual
new M. This necessary robust bound does not construct a low-failure proof
from an approximate assignment. Canonical interpolation/Euclidean quotient
can reject on almost all field points for a nonsatisfying approximation.

[Implementation 4d8bb3c5](https://github.com/yo4e/PvsNP-Cartography/commit/4d8bb3c519be37d1c1956aa22acb2cefe9ee5d24)
and all 23 implementation files passed immutable API and Git blob/byte
readback. Three suites passed ordinary and optimized execution locally and
from the immutable commit, for 12 recorded stored-output-equal runs.
[Execution evidence](../expeditions/050-uniform-recursive-degree/execution-evidence.md)
records actual hashes, timings, scopes and Issue readbacks. The record
commit changes no programs/results and is itself re-fetched before the
completion report. No new Lean/CI, external acceptance, novelty claim,
universal low-degree completeness or P-versus-NP result is claimed.

Next: [Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40), prove
or falsify a quantitative converse connecting approximate source assignments
to sufficiently few actual low-degree verifier failures. Allow all shared
raw/gate choices and all satisfying witnesses; pay degree, description,
counting time and the valid gap together. BV14's direct structured-CSP
interface already handles exact assignment verification. Further affine
toys, tag enumeration and compiler-artifact-only obstructions are parked.
Issues #8/#15 remain separate. No write blocker or unapplied implementation
patch remains. This checkpoint does not authorize another research session.

# Previous checkpoint — accepting degree and compiler boundaries

November 28, 2026 JST, freshly approved night beginning at 22:22.
[Expedition 049](../expeditions/049-accepting-seed-degree/conclusion.md)
completes the scoped milestone of
[Issue #38](https://github.com/yo4e/PvsNP-Cartography/issues/38).

Canonical interpolation preserves the exact Boolean degree r of a genuine
satisfying assignment. For the source outer residual, put S=|H| and let c be
the clause-selector codimension. Under the honest A cutoff <=S/2 and
3S<|F|, the forced quotient B has degree at most D0=max(c+3r,1+r), and one
public Frobenius-based outer Boolean circuit has honest gate degree <=D0+1.
The division filtration and all hypotheses are written explicitly. These
are exact degree statements, not approximation-stability guarantees.

The new source-shaped two-level residual is fully classified: exactly three
accepting used field proofs, all with affine raw rows. The affine A cutoff
explains the ease. Separately, every honest degree-less-than-32 root
polynomial in the actual GF(256) two-level geometry keeps its maximum
Boolean degree through normalized raw RS extension. Fixed low vanishers
and jointly affine coordinates are the essential hypotheses.

Boolean compiler choices can create auxiliary degree and distance. The live
bent control preserves raw NO minimum 32; its minimum affine signed-charge
distance is 54, yet its actual affine failure minimum is 8 below half-gap 16.
A failed sufficient approximation criterion is not a failed counting
certificate. Exact interpolation can also spread one assignment error to
241 of 256 root-symbol errors. These distinctions are retained as controls.

[Implementation 6835b3af](https://github.com/yo4e/PvsNP-Cartography/commit/6835b3af0765a72fa0d90e8db0a4288e88221c3a)
and all 21 files passed immutable API and Git blob/byte readback. Four suites
passed ordinary and optimized execution locally and from the immutable
commit, for 16 stored-output-equal runs. The subsequent record commit updates
evidence and checkpoint documentation without changing programs or results.
[Execution evidence](../expeditions/049-accepting-seed-degree/execution-evidence.md)
records exact hashes, times and scopes. No new Lean/CI, external acceptance,
novelty, universal low-degree completeness or P-versus-NP result is claimed.

Next: [Issue #39](https://github.com/yo4e/PvsNP-Cartography/issues/39), prove
or falsify a uniform honest-degree bound through the growing recursive RS
geometry and its actual Boolean predicate. Track seed-dependent low bases
and coefficients; preserve physical sharing; distinguish weighted proof
distance from actual clause failure. Park further affine-toy enlargement
and compiler-invariant auxiliary-degree claims. Issues #8/#15 remain
separate. No write blocker or unapplied implementation patch remains. This
checkpoint does not authorize another research session.

# Previous checkpoint — recursive row normalization and its limit

November 28, 2026 JST, one freshly approved research session.
[Expedition 048](../expeditions/048-recursive-row-normalization/conclusion.md)
completes [Issue #37](https://github.com/yo4e/PvsNP-Cartography/issues/37).

A public inverse shuffle of each canonical physical address restores the root
seed order and extracts only fresh coordinates into a row tag. Every fixed
offset query becomes a constant row plus z XOR delta, with all aliases intact.
For fixed rate exponent a, the normalized row count is polynomial in k. An
explicit globally shared row-label table therefore fits the hierarchy ledger;
the growing-a one-level table obstruction does not apply to these rows.

Direct shared row polynomials subsume all such guessed-layout certificates at
the same query degree. At a fixed used-cell error budget, arbitrary adaptive
tags improve global degree over public dense tags by at most ceil(log2 R).
Full-row query coverage also subsumes globally consistent recodings whose
actual query values are low degree. The conditional hierarchy argument locates
an existential-completeness obstruction on infinitely many hard-family YES
lengths, without selecting only one difficult witness.

At k=8,a=3 the first genuine two-level geometry has 64 rows and 16,384 symbols.
All 1,196,032 direct query comparisons and 16,384 alias controls agree. The actual
GF(256) residual fixture preserves its 0/221/221 rejected-seed counts after
transport; this remains a field-symbol result. Its named YES raw A/B rows are
affine, while no full Boolean-gate or unknown-witness degree claim is made.
Explicit shear, parity and padding controls preserve the failed shortcuts.

[Implementation bbbc7cf9](https://github.com/yo4e/PvsNP-Cartography/commit/bbbc7cf9f7d1b3ce389a9af276b72f1e27be4183)
and all 20 files were re-fetched and compared with Git blob bytes. Four suites
passed normal/-O locally and again in eight executions from the immutable
remote source. [Execution evidence](../expeditions/048-recursive-row-normalization/execution-evidence.md)
records actual hashes and outcomes. No new Lean/CI, independent external
review, mathematical novelty or P-versus-NP separation is claimed.

Next: [Issue #38](https://github.com/yo4e/PvsNP-Cartography/issues/38), identify
residual-constrained accepting seed dependence and the appropriate Boolean
weighted-error obstruction, or a stronger counter for structured high-degree
rows. Park further tag enumeration as an asymptotic route. Issues #8/#15 remain
separate. No write blocker or unapplied patch remains. This checkpoint does
not authorize another research session.

# Previous checkpoint — proof layouts, public structure and quantifiers

November24,2026 approved night; completed after midnight November25 JST.
[Expedition047](../expeditions/047-witness-layouts/conclusion.md) completes
[Issue36](https://github.com/yo4e/PvsNP-Cartography/issues/36). A public symbolic
dictionary of dimension L and seed degree delta gives a fixed injective
coefficient/rank layout with exact degree at most delta+1 and explicitly
exponential-in-L address cost. The standalone twelve-row constrained relation
has three satisfying proofs with identical tags, exact and budgeted degree3,
Q'=1024 versus64, raw NO minimum4 and exact signed sigma9/2 or5.

The old growing YES fixture is unique on used bits. A separately defined
shared-RS code-only relaxation has 2sk independent systematic bits; at
polynomial storage, degree O(log k) cannot approximate every satisfying
witness to O(s) absolute errors eventually. At GF128, X^3 has exact nearest
affine distance42 on112 used raw cells in the original tag layout. This
relaxation inherits no outer-residual NO gap and does not refute existential
completeness.

A guessed map Lambda and polynomial P can still decode one global proof,
pi(i,z)=P(Lambda(i),z). Witness dependence is not intrinsically unsound;
occurrence-dependent detachment is. Collisions retain NO soundness but can
change sensitivity. The explicit map in the growing compiler costs
Omega(N*k*t) bits/time and cannot fit the intended o(N) clock.

[Implementation7031fd25](https://github.com/yo4e/PvsNP-Cartography/commit/7031fd2597f520933ddcfc0e86dd69dfad00fdfb)
was accepted and all18 files/commit/tree re-fetched. All three exact suites
passed normal/-O/stored comparisons, including another six executions from
the immutable remote snapshot. [Evidence](../expeditions/047-witness-layouts/execution-evidence.md)
contains the actual hashes and outcomes. No new Lean or CI result, novelty,
external review or P-versus-NP result is claimed.

Next: [Issue37](https://github.com/yo4e/PvsNP-Cartography/issues/37), cost a
succinct public or guessed layout in the residual-constrained fixed-rate
recursive source verifier. Identify constant row tags versus seed-dependent
path labels, preserve one global decoding map, and pay descriptor, composed
degree, template count, soundness and precision together. Do not substitute
another larger one-level toy. Issues8/15 are unchanged. No write blocker or
unapplied patch remains. This checkpoint does not authorize another night.

# Previous checkpoint — growing cross and coefficient-labelled proof rows

November 24, 2026 JST. Expedition 046 parameterizes the designed one-level
cross compiler, reproduces the exact GF(128) census and generates GF(512).
For s=2^a, k=2a+1, the written all-assignment argument gives
V_NO=2s^2-2s-3, sigma=3s-1; compact Q lies between Omega(s^4 k) and
O(s^5 k^2). The actual two cubes are 2^22 and 2^27, with NO minima
109/477, sensitivity 23/47 and arbitrary-bit radius 4/10.
This is not a general recursive verifier census.

The named compact honest references have exact and budgeted minimum degree
17 and 20 over free padding. Direct odd-parity certificates in wholly used
subcubes force at least 16 and 64 wrong bits at one lower degree.
A new injective coefficient-tag layout reduces the exact degree to 15 and
16 at 16x/64x address-cube cost; GF(512) also has an unequal-prefix
completion of degree <=17 at 16x cost. The basic written family scheme
achieves degree O(log k) at Q'=O(s^7 k^2) for the explicit known reference.
The approximation rate worsens, and the layout depends on the honest row
signatures. It does not apply automatically to unknown witnesses.

A fixed-layout counting obstruction for unrestricted independent constant
rows shows why the universal low-degree generalization fails. It does not
exclude structured satisfying proofs. Shared-field and inverse-sibling
attacks were replayed. Code [6d632a3e](https://github.com/yo4e/PvsNP-Cartography/commit/6d632a3e5392bde5fc4b005d4790e52747f8e47e)
was re-fetched at its immutable commit and executed in V8 with exact full
JSON readback equality. The direct parity and gate-charge checks are recorded.
No new CI or Lean run, independent external review or novelty claim.

[Conclusion](../expeditions/046-growing-cross/conclusion.md) ·
[Derivation](../expeditions/046-growing-cross/derivation.md) ·
[Execution evidence](../expeditions/046-growing-cross/execution-evidence.md).
#35's scoped milestone is complete. Next frontier [#36](https://github.com/yo4e/PvsNP-Cartography/issues/36):
witness-independent structural encoding of a nontrivial proof family or
a precise obstruction. #8 and #15 are unchanged. No P-versus-NP separation.
This checkpoint does not authorize another nightly session.

# Previous checkpoint — sparse A reads and four-error precision

November21,2026 JST evening. Expedition045 replaces the whole-A membership
check with23 fixed offsets forming the union of complementary binary
subspaces. Every two passing stars overlap twice, so one affine polynomial
explains all A values used at accepting seeds. Together with the unchanged
shared B recovery this retains the exact NO raw minimum109 over arbitrary
field/gate/copy/public assignments.

The actual cap21 compiler has exact uniform unrestricted signed sensitivity23
and the same padded Q=4,194,304 for YES and NO. Its strict uniform-error
threshold109/96,468,992 improves the previous cap126 budget by128/23, and
any four physical YES-bit errors yield at most92 failed pairs, below the
NO minimum109. This removes the old automatic zero-error quantization
obstruction. It does not construct a useful low-degree approximant or
transport the old encoded proof function's approximation guarantee.

Eight- and29-offset Hamming-ball alternatives were attacked with globally
consistent noncode A and honest shared B tables. They admit106 and108
NO-rejection witnesses; carrying over109 from their exact affine kernel
would have been false. The selected cross rejects those splices128 and124
times. Their counterexamples and the graph certificates for surviving weaker
bounds remain in the expedition and graveyard.

A direct algebraic audit distinguishes padding from approximation error.
The named honest YES proof with zero-filled padding has exact GF(2) degree
18 on 22 address bits. Its used addresses form a downward-closed prefix.
Deleting ANF coefficients outside that prefix preserves all queried bits
and supplies a degree 17 completion. This is optimal over every padding
choice: the fully fixed 21-dimensional subcube x21=0 has degree 17, so
every degree 16-or-lower polynomial makes at least 16 errors on used bits.
That also excludes every fixed mixture at the strict 109/23 mean-error
budget. Thus both exact and budgeted minimum degree over padding are 17
for this named physical proof. Other satisfying proofs and growing-family
degree costs remain unresolved. [Zero-padding audit](../expeditions/045-sparse-affine-reads/degree-notes.md)
· [Completion](../expeditions/045-sparse-affine-reads/padding-notes.md)
· [Padding-independent bound](../expeditions/045-sparse-affine-reads/padding-bound-notes.md).

The designed one-level family has a written extension with s=2^a,
V_NO=2s^2-2s-3 and canonical reader load3s-1. Its actual parameterized
compiler census, padded Q_a and low-degree approximation behavior remain
unresolved; only GF(128) is fully compiled here. The full recursive source
family requires its own B recovery and costs. Issues8/15 remain separate.

[Conclusion](../expeditions/045-sparse-affine-reads/conclusion.md) ·
[Derivation](../expeditions/045-sparse-affine-reads/theory-notes.md) ·
[Execution evidence](../expeditions/045-sparse-affine-reads/execution-evidence.md)

[Code 47910b0a](https://github.com/yo4e/PvsNP-Cartography/commit/47910b0aa120794143477268fc02056a72c73b08)
passed completed [run 44912211021](https://github.com/yo4e/PvsNP-Cartography/actions/runs/44912211021),
job 136870212842, Python 3.13.5. All six normal/-O outputs matched; all 39
added/changed files were re-fetched and matched their text and Git blob
hashes. Actual replay output and manifests are archived in the evidence.
Issue 34 is complete. The next research target is
[Issue 35](https://github.com/yo4e/PvsNP-Cartography/issues/35): price the
growing one-level family and the degree of its actual proof functions.

This checkpoint records written arguments and finite executable checks,
not new Lean acceptance, novelty, external review, a general circuit lower
bound or P-versus-NP separation. Fresh approval is needed for another night.

## Previous checkpoint — exact compiler gain and the zero-error obstruction

November 21 JST. Expedition 044 changes the actual GF(128) compiler's exact
unrestricted signed sensitivity from 288 for the named original honest YES
reference to 128. Cap 126 adds 2,603 private copy rows while retaining the same
Q=4,194,304 cube on both YES and NO. The NO raw violation minimum remains 109.
The sharp linear sufficient error budget improves by exactly 9/4 to
109/536,870,912. The old upper bound is a regeneratable true-literal allocation;
the new one is an all-error gate charge with an attaining singleton.

**This finite budget is still below 1/Q.** A deterministic approximant must be
exact. A qualifying polynomial mixture must contain an exact polynomial with
positive probability, so the existential approximation class is not enlarged
for the respective encoded truth function. The retained full-A predicate
forces sigma>=N in the stated private encoding, while V_NO<=N. Private fanout
optimization alone cannot escape this regime. [Proof](../expeditions/044-bounded-fanout/zero-error-regime.md)

The general compiler derivation gives sigma<=max(mu,f+2), preserves the field
NO minimum, and costs at most four times the old cube under explicit canonical
query/private-row hypotheses. Symmetric weighting of shared decision buffers
cannot improve its optimized unshifted baseline; a preserved asymmetric
counterexample limits that statement. These are written arguments with finite
controls, not new Lean or externally reviewed results. [Scopes and attacks](../expeditions/044-bounded-fanout/conclusion.md)

[Code cb7d76f9](https://github.com/yo4e/PvsNP-Cartography/commit/cb7d76f9df7f8fa94cc3194c46afbf9af5de7873)
passed completed [run 44766593485](https://github.com/yo4e/PvsNP-Cartography/actions/runs/44766593485),
job 136392727923, Python 3.13.5. All three normal/-O outputs matched. Actual
commit metadata, all 21 committed files and completed job output were retrieved
and compared. [Session evidence](../logs/2026-11-21-bounded-fanout.md)

[Issue 33](https://github.com/yo4e/PvsNP-Cartography/issues/33#issuecomment-7043941266)
is completed in this scope. [Issue 34](https://github.com/yo4e/PvsNP-Cartography/issues/34)
is the earliest unblocked research frontier: change the full-A reader burden
while retaining enough NO rejection to reach V_NO>sigma, preferably growing
in a costed family, or justify a smaller degree-restricted error sensitivity.
Exact code-space characterization alone is insufficient. Issues 8/15 retain
their separate review scopes; the full recursive gate census and unpaired
GF(256) optimum remain unresolved. No write blocker or unapplied patch remains.
This checkpoint does not authorize another session.

## Previous checkpoint — dispersed shifts and their Boolean cost

November 18 JST. Expedition 043 reconstructs the packed AGHP sampler, reducing the previous explicit fixed-translation budget by a squared logarithm in the fixed-rate, inverse-polynomial error regime. The exact physical-cell reader multiplicity is at most 2^(2a)+2^a−1, so distinct-call pooling saves only a rate-dependent factor. Packed masks eventually have almost entirely disjoint physical views.

A dense, full-rank, pairwise-separated mask family still permits near-total acceptance of any prescribed root. A separate shared decision-buffer compiler can erase amplified field rejection at one copy violation per original failed decision. These failures explain why the next useful quantity is gamma N/(Q sigma): actual NO rejection over address storage and signed failure sensitivity. Private replication can amortize shared overhead, so no universal compiler impossibility is asserted.

[Expedition 043: exact scopes and four replays](../expeditions/043-dispersed-shifts/conclusion.md) · [November 18 evidence](../logs/2026-11-18-dispersed-shifts.md). [Issue 32 is completed](https://github.com/yo4e/PvsNP-Cartography/issues/32#issuecomment-6970482138); [Issue 33 is the next frontier](https://github.com/yo4e/PvsNP-Cartography/issues/33). For a changed compiler use the actual precision V_NO/(Q sigma_YES), re-establishing its NO violation numerator. [Code60290f6a](https://github.com/yo4e/PvsNP-Cartography/commit/60290f6aea4d57df4708863b456e55386ca1d8c5) passed [run44247492467](https://github.com/yo4e/PvsNP-Cartography/actions/runs/44247492467); all four normal/-O outputs, actual job logs and re-fetched files matched. The packed sampler is prior art. General model-specific deductions are written arguments with bounded controls; novelty, new Lean checking and external review are not claimed. The full recursive Boolean gate census and the secondary unpaired GF(256) optimum remain unresolved. Issues8/15 retain their distinct review scopes. This checkpoint does not authorize another session.

## Previous checkpoint — agreement on accepting root sites

November 17 JST. Under any polynomial-size fixed-translation schedule at constant rate and unbounded depth, one physically shared proof can accept many zeros and a conflicting one. A two-polynomial splice also exceeds the honest outer residual's root cap. At GF(256), 67 joint acceptances are possible on the unpaired designed NO fixture, versus at most 35 for an honest polynomial.

A quantified repair obtains one polynomial on a 1−ε fraction of accepting sites with polynomially many fixed masks for inverse-polynomial ε. The unchanged two-level verifier has sharp uniform rejection-to-distance coefficient 2/3. The base physical-read overlap now has an exact shape formula and grows linearly with seed dimension at fixed rate. Sublinear-rank translations allow near-total acceptance of any prescribed root, including a far word of exact distance 1−2^(−a) and a reciprocal witness for the designed NO residual. This excludes polynomial-size subgroup schedules as a route to constant soundness at unbounded depth. [Next cost frontier, Issue 32](https://github.com/yo4e/PvsNP-Cartography/issues/32). These generic statements are written derivations; the finite witnesses and reconstructions have separate executable checks. [Expedition 042](../expeditions/042-accepted-sites/conclusion.md) · [Verification and frontiers](../logs/2026-11-17-accepted-sites.md) · [Issue 31](https://github.com/yo4e/PvsNP-Cartography/issues/31)

## Previous checkpoint — recursive rejection versus distance

The November 14 JST session gives a positive-distance counterexample to the unmodified bundled verifier for two recursive levels. Over GF(256) it rejects 128 seeds, while every degree-31-or-lower polynomial differs on at least 162 of its 256 root symbols. A second fixed XOR-translated test on the same proof restores sharp rejection at least equal to distance. The general two-level derivation treats both affine and cubic outer columns. On the designed GF(256) field-constraint NO instance the resulting sharp minimum is 221 rejected seeds; a YES witness passes every seed. These counts concern symbol-level public seeds.

Four translated reads also give a written three-level result for rate exponent three and dimensions ten and eleven. The dimension-ten route enumeration covers every seed. For unbounded dimension, the cost of certifying a whole outer row from a single acceptance is exponential; the frontier is a polynomial-cost accepted-site argument. [Scope of this obstruction](../expeditions/041-two-level-distance/whole-row-limit.md)

[Expedition 041](../expeditions/041-two-level-distance/conclusion.md) · [Completed Issue 30](https://github.com/yo4e/PvsNP-Cartography/issues/30#issuecomment-6878101552) · [Next research question, Issue 31](https://github.com/yo4e/PvsNP-Cartography/issues/31) · [Chronological evidence](../logs/2026-11-14-two-level-distance.md)

## Previous checkpoint — a shared recursive verifier

The November 13 JST session generated and checked one recursive level over a translated GF(128) root. On a designed NO instance the sharp minimum is 109 failed physical clause–seed pairs out of 10,717,568. An honest YES witness has zero failures. The physical sharing of parent and sibling cells matters: either detached-copy mutant can accept 127 of 128 seeds on a proof that the joined verifier rejects everywhere. The exact finite witness replay is separate from the written lower-bound argument for arbitrary assignments.

[Issue 28](https://github.com/yo4e/PvsNP-Cartography/issues/28#issuecomment-6856525926) is complete in its scoped source-variant and conformance sense. [Issue 30](https://github.com/yo4e/PvsNP-Cartography/issues/30) asks for the two-level rejection–distance tradeoff. A single changed auxiliary cell already shows why the first-level row-wide verdict cannot be reused at the next depth. [Expedition 040](../expeditions/040-recursive-verifier/conclusion.md) · [Session evidence](../logs/2026-11-13-recursive-verifier.md)

## Previous checkpoint — unary counting and a generated base verifier

The November 12 night session produced two generated GF(32) base instances with exact minimum rejection counts 0 and 25 out of 469,056 clause–seed pairs. The occurrence and line-interpolation arguments give costed inverse-polynomial uniform-error implications on infinitely many occupied YES lengths for separately encoded E^NP proof functions. Their status is a written derivation using published theorems. The five finite suites passed on the pinned code; there is no new Lean result.

[Issue 29 is completed](https://github.com/yo4e/PvsNP-Cartography/issues/29#issuecomment-6828212368). [Issue 28 remains open](https://github.com/yo4e/PvsNP-Cartography/issues/28#issuecomment-6828211809) for the first end-to-end recursive child with shared parent and sibling cells. [Expedition 039](../expeditions/039-unary-overlap-counting/conclusion.md) · [Verification and session log](../logs/2026-11-12-unary-and-verifier.md)

## Previous checkpoint — recursive query fibers

## Expedition 038

The written BV14 variant retains every root seed bit for fixed XOR-offset leaf reads. Seed-pin clauses retain all but one. The remaining transfer compares the density and soundness losses to a sufficient approximation precision; the unary construction avoids conditioning on a general binary instance. The full compiler has not been executed. [Conclusion](../expeditions/038-recursive-query-fibers/conclusion.md) · [November 11 log](../logs/2026-11-11-recursive-query-fibers.md) · [Issue 28](https://github.com/yo4e/PvsNP-Cartography/issues/28) · [Issue 29](https://github.com/yo4e/PvsNP-Cartography/issues/29)

## Expedition 037

Full XOR-tagged copies preserve the fixed-degree error ratio. In the BV14 report, the parent-membership marker printed in §6.3 is reversed for the row origin displayed there. A one-level coordinate check resolves the convention; the final binary-address fiber bound and adequate fixed-input approximation remain open in [Issue 28](https://github.com/yo4e/PvsNP-Cartography/issues/28). See the [conclusion](../expeditions/037-source-query-audit/conclusion.md) and [nightly log](../logs/2026-11-10-source-query-audit.md).

## Previous checkpoint — fixed global proof and query capacity

Freshly approved 2026-11-10 JST session. Research lead: 月野テンプレクス. **Issue27 is CLOSED/completed; Issue28 is the next source-dependent research question.** Issues8/15 retain their older independent-review scopes. This checkpoint is not authorization for another session.

## Accepted formal result

The actual pointwise GF2 polynomial-mixture predicate now connects to one positive-mass polynomial shared across all signed three-query OR tests. Actual constant/variable/negated-variable substitutions preserve evaluation and degree; the signed OR has degree at most3D. Actual subset-zeta outputs equal the accepting counts, and proved inverse maps connect the head/tail enumeration to the ORIGINAL full randomness cube. The final rational threshold is an exact integer comparison. Soundness explicitly ranges over all global proof functions, not independently resampled answers.

Accepted source **443fc96147b8bd616f82250eeb14c1484510e694**, tree53d6b566eaa773c8b427e40179dbf152db1e74a8. Completed SUCCESS run42728862159/job129541435980: strict --wfail9083 jobs,1594 namespace declarations within unchanged[propext,Classical.choice,Quot.sound]. ModulusAudit has76 named reports/20 explicit signatures, of which33/13 concern the new adapter. Actual source/commit/diff/audit and full completed output were retrieved. This is kernel acceptance and author statement inspection, not independent semantic review, second-kernel checking or a costed executable proof.

The substantive November9 work was recovered from live history despite the missing final chat report. An inherited HTTP504 download failure was followed by actual proof-script diagnostics. Two repairs fixed representation/reindexing without weakening statements. See ../expeditions/035-fixed-proof-adapter/execution-evidence.md and ../../PvsNP-Cartography/graveyard/2026-11-10-fixed-proof-recovery.md (repository-local equivalent: ../graveyard/2026-11-10-fixed-proof-recovery.md).

## Written mathematical continuation, outside Lean scope

Expedition036 derives the finite real-weight capacity criterion for allocating each test's mass to its true addresses: kappa=N*max_S forced_true_mass(S)/|S|. It gives one-global-polynomial expected failure <=kappa*uniform-error. Deterministic selectors lose at most a sharp factor3.

The certificate optimum is NOT the actual signed-error optimum: false literals impose additional constraints. Writing C for the exact unrestricted global-proof error constant, C<=kappa always; for non-tautological width-three clauses the separate written argument gives **C<=kappa<=4C**, with factor4 attained by seven weighted clauses and an actual degree-one polynomial on a two-bit address cube. This quantifies certificate loss, not a runtime speedup or a guarantee for the external PCP construction.

These are author-written finite derivations and exact controls, not independently reviewed or Lean-verified theorems. No novelty promotion is made. Core arguments: ../expeditions/036-query-capacity/capacity-and-transfer.md and sharp-signed-gap.md. Countermodels: ../graveyard/2026-11-10-capacity-optimality.md. Arbitrary projection maps still allow concentrated queries that defeat uniform-average error.

## Completed finite evidence

Code checkpoint **b742079296f15da7790a2e9eb711b89031fea57e**, treefb71bdd7eea96de3bf39eacec5409275e8f70de6, passed completed SUCCESS run42730390055/job129546608938. All four normal/-O/stored-output comparisons and compilation checks succeeded. Inherited adapter controls include9984 exact head counts and25830 threshold comparisons. New capacity tests cover12037 graphs and2151 signed families; the sharp-gap checker covers3146 exhaustive plus200 seeded families and named countermodels. Exhaustive scope is explicitly bounded. Actual new code/results/commit, local hashes and completed remote output were compared. See both expeditions' execution-evidence.md files.

No write/security blocker or unapplied patch remains. Local Git DNS and missing Lean/Lake were bypassed only by the already-authorized connected GitHub/Actions route. No axiom policy or paid-resource setting was changed. Later record commits are not additional mathematical execution evidence.

## Next decision

Issue28 asks whether the ACTUAL projection-PCP construction, or a specified soundness/degree-compatible modification, has a useful query-congestion or signed-error bound. A max-flow on an explicit exponentially large graph is not an efficient succinct selector. True-address sets may depend on the unknown satisfying proof. A useful loss must beat the soundness gap; uniform-average error does not automatically admit pointwise amplification. Inspect source structure before adding generic infrastructure, and park the route if a source-level obstruction defeats it.

External PCP/hierarchy proofs, costed Python refinement, independent semantics and a second kernel remain separate gaps. Earlier MOD3/counting/circuit results and failed uniform-cover usefulness are retained. No E^NP-to-NP substitution, unrestricted separation, barrier escape or P-versus-NP result is claimed.

Previous complete status: history/2026-11-10-pre-fixed-proof-status.md, original blob8d5d6a05334e391bafdb92dcd276623874bc05ea. Previous complete formal ledger: ../reports/2026-11-10-pre-fixed-proof-ledger.md. Session log: ../logs/2026-11-10-fixed-proof-query-capacity.md. Further work requires fresh approval.
