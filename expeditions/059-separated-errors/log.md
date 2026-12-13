# Execution and internal review — Expedition 059

Approved night: December 12, 2026 JST. Base commit:
`9b1020818837e30fae77b1552b5448168feabab6`.
The latest scheduled request was retrieved and matched to the steward's
fresh approval before substantive research. The contract and its mandatory
documents, current open Issues, recent commits and 058 records were read.
No earlier night's approval was reused.

## Research loop

1. The surviving gap allowed inverse-only errors outside a smaller quadratic
   flag. The finite branch implemented the complete enlarged-cover search.
2. Theory and source-audit branches separately reconstructed the flag-degree
   bound `a floor((D+1)/a)`, equating inverse-only and joint optima at this cap.
3. GF(32) elimination rejected target 16, then target 15, and found target-14
   witnesses. Continuing the bounded question thus determined an optimum.
4. The lead implemented another exhaustive verifier using 55 binary
   coefficient variables, additive-coordinate orbit representatives, and
   explicit enumeration without aggregated prefix rejection. It rejected
   all target-15 systems.
5. A polynomial-basis Python replay checked all 173 retained attaining
   witnesses on the full GF(1024) cube, including actual ANF degrees, pins
   and joint errors. It also replayed the previous degree-five upper bound.
6. The first witness was factored into three weighted affine-flat products.
   Independent small-field interpolation and incidence checks reproduced
   its coefficients and geometry. A tempting low-support classification
   was refuted and retained in the graveyard.
7. The lead inspected both elimination methods and the witness code. A
   same-model skeptic checked mathematical coverage and source alignment.
   A wording repair separated the arbitrary flag hypothesis from the
   constructed flag's no-extra-error conclusion.

The branches shared model lineage, repository context and intermediate
messages. This is internal review. Different exhaustive implementations
reduce implementation risk but share a mathematical reduction; they are not
independent proof kernels. No external/human review or new Lean run occurred.

## Completed local checks

Observed runtime: GCC C++ 14.2.0 (Debian 14.2.0-19), Python 3.12.16.
The search branch used C++17 at `-O3`; the lead replayed its final source at
`-O2 -Wall -Wextra -Werror`. The independent binary verifier used
`-O3 -Wall -Wextra -Werror`. Compilation and all replay commands completed
with exit code zero. No timing or hardware performance claim is made.

| Check | Exact outcome |
|---|---|
| Target 16, GF(32) search | 4,491,904 flag/subset incidences; none feasible |
| Target 15, GF(32) search | 9,151,616 incidences; none feasible |
| Target 14, GF(32) search | 16,388,640 incidences; 1,330 feasible; 173 orbit witnesses saved |
| Independent target-15 binary search | 9,151,616 explicit subsets; none feasible |
| GF(1024) positive replay | All 173 witnesses have inverse/flag degree four and 561 joint errors |
| Degree-five comparator | Inverse/flag degree five/four; 363 joint errors, 11 fibers |
| Geometry replay | Three-product coefficients match; residual union size 18 |
| Refuted-classification control | Support 16, full affine span, output rank 3, scalar weights 8 and 12 |
| Python normal and optimized modes | Witness and geometry outputs byte-identical to stored JSON |

The search counts incidences, which may duplicate a global success set under
different flags. These are coverage metadata, not distinct-object counts.
Known feasible interpolation and contradictory equations exercise the actual
elimination routines. All Python mathematical guards remain active under `-O`.

[finite.md](finite.md) contains the primary-search and witness commands.
The independent exhaustive and geometry replays are:

```bash
c++ -std=c++17 -O3 -Wall -Wextra -Werror expeditions/059-separated-errors/verify_exhaustive.cpp -o /tmp/pvs059-verify
/tmp/pvs059-verify > /tmp/pvs059-binary.json
cmp /tmp/pvs059-binary.json expeditions/059-separated-errors/exhaustive-binary-results.json
python expeditions/059-separated-errors/check_geometry.py > /tmp/pvs059-geometry.json
python -O expeditions/059-separated-errors/check_geometry.py > /tmp/pvs059-geometry-optimized.json
cmp /tmp/pvs059-geometry.json /tmp/pvs059-geometry-optimized.json
cmp /tmp/pvs059-geometry.json expeditions/059-separated-errors/geometry-results.json
```

## Record and next entry

The finite optimum, general free-flag reduction, positive geometry, failed
shortcut, README and current-status checkpoint are recorded together. The
completed commit and published-file replay are to be linked from the
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) session comment
after their actual re-fetch. This log does not certify a remote write before
it happens.

The next entry concerns scalar-component support geometry and weighted
spectral cancellation in growing dimensions. The five-bit half-error
question is closed in this model; the broader compiler question stays open.
A later nightly session requires fresh approval.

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
