# December 12 approved night — the separated-error gap

[Expedition 059](../expeditions/059-separated-errors/conclusion.md) closes
the first norm-cover degree gap left by 058. At `a=2,b=5,D=4`, the exact
maximum inverse and joint success is 14 of 31 nonzero norm fibers. The
minimum is 17 bad fibers; one-half error precision needs degree five.
This is an exact finite computational result, with no new Lean or external
review claim and with novelty unknown.

A general reduction supplies a zero flag of degree at most
`a floor((D+1)/a)` without additional inverse errors. For each fixed complete
norm cover, inverse-only and joint feasibility coincide outside the residue
class `D=a-1 mod a`. Exact inversion witnesses the necessary extra degree
at an exceptional cap.

The target-15 exclusion was implemented twice: GF(32) prefix elimination and
a separate explicit GF(2) search on 55 variables. Both reject all 9,151,616
flag-indexed success subsets. A polynomial-basis checker evaluates 173
attaining witnesses on every GF(1024) address and confirms actual degree
four and 561 joint misses. The degree-five erasure comparator has 363 misses.

The positive example has a three-product geometry beyond the previous
two-product ansatz. Three eight-point flats have two-point pair intersections
and no triple intersection. Their weighted residual has eighteen support
points including zero. A tempting support classification was refuted by an
explicit rank-three quadratic and preserved in
[graveyard 059](../graveyard/059-separated-error-shortcuts.md).

Park the five-bit degree-four half-error route. Next study how dependent
flat products can cancel costly coefficients while retaining high
simultaneous success and a succinct description. The larger
`a<b-s-1` region, the full aligned-chain bound from 055, the general
`O(d+log k)` verifier converse and machine-image problem keep their earlier
status. [Execution and internal review](../expeditions/059-separated-errors/log.md)
· [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40).

This records one approved session, not standing permission for the next.

## Initial publication attempt blocked

At 2026-12-13 00:06 JST, automatic approval review rejected the command
that would push the local research commit to public main. Its stated reason
was that the short approval did not explicitly authorize the public
default-branch update. Local research commit
`952706cdd9627e1b478138c8ed9f8fffae54e950` exists. A read-only GitHub branch
fetch then confirmed remote main still at
`9b1020818837e30fae77b1552b5448168feabab6`. No Issue update or alternative
publication route was attempted.

The reviewed mathematical work is complete locally. The pending main update,
Issue 40 body and subsequent published-file replay require explicit approval
for public application. An exact patch, file hashes, review summary and
Issue body draft are retained as the handoff; this is not a claim of a
successful GitHub commit or public certificate upload.
