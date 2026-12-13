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

## Publication completed — 2026-12-14 JST

The user approved the explicit follow-up request to apply this reviewed work
to public main and Issue 40. This resumed publication of Expedition 059; it
did not start a new research session. Remote main was rechecked at
`9b1020818837e30fae77b1552b5448168feabab6` before the write.

The command-line retry lacked GitHub credentials. The authenticated GitHub
connection then recreated the two reviewed trees exactly and advanced main
with a non-forced, expected-head update:

- [Published research commit](https://github.com/yo4e/PvsNP-Cartography/commit/c39e5bc105da820a41fe4d18a643dc8a97639b62):
  `c39e5bc105da820a41fe4d18a643dc8a97639b62`, tree
  `56418f6427aee60b744f444ba522acc35d71aeca`.
- [Published handoff snapshot](https://github.com/yo4e/PvsNP-Cartography/commit/873365d829b094fc7a610dc3762c24d2347be117):
  `873365d829b094fc7a610dc3762c24d2347be117`, tree
  `9ec90aa073978438f74b571d38bcaa97fdc2641a`.

These trees are identical to local commits `952706cdd9627e1b478138c8ed9f8fffae54e950`
and `775a6dec99a2aac06afa177fa6a2aaa9b9a2f31b`, respectively. API commit
metadata changed their commit IDs; the reviewed file contents did not change.
The preceding blocked-attempt account is retained as history and its pending
status is now resolved.

All 22 changed files were fetched through GitHub at the immutable handoff
commit and matched the approved snapshot byte-for-byte, including SHA-256
checks. The inherited 058 witness data was fetched for replay as well.
Using only these fetched files, the following outputs matched their stored
JSON byte-for-byte:

| Published-file replay | Verified result |
|---|---|
| Primary GF(32) target-15 search | 762 scalar flag orbits, 9,151,616 flag/subset incidences, 0 feasible |
| Independent explicit GF(2) checker | 55 variables, all 9,151,616 subsets explicitly tested, 0 feasible; two positive controls and one contradiction control passed |
| Full GF(1024) witness checker, normal and `-O` | All 173 witnesses, degree 4/4 and 561 joint misses; degree-five comparator 5/4 and 363 joint misses |
| Geometry checker, normal and `-O` | Three-flat witness and failed-classification counterexample reproduced |

Compiler: GCC 14.2.0 (Debian 14.2.0-19); Python 3.12.16. The independent
binary checker was additionally compiled with `-pedantic`. The outputs'
SHA-256 digests are:

- Target 15: `292c9c7befd039abc2cbb5793457476fa87c254fc4493567d897fb3d7e9eb35f`.
- Explicit binary search: `f33aec8b2c411f08cf24708d1e01d6972c1b1313d60993f3a8d3bf93381c70ce`.
- Witness replay: `f3b6fe2bc0378ada3ada9801915095952dffcefa1da88d339b227bf311ffb7d8`.
- Geometry replay: `11c2c11585068a27a096f3e0b7d32b5afa5e722af5cbef0e6918e7cf120148a8`.

Issue 40's body was updated with the 059 frontier and immutable published
links while retaining its previous records. It remains open.
[Published-file replay evidence](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7675129387)
records the completed checks and unchanged scientific limitations. A separate
read-only internal audit verified the actual remote commit chain and central
proof documents. Neither that audit nor the computational replay is external
review or Lean verification; novelty remains unknown.

Publication of this approved session is complete. The next research entry
and its requirement for fresh nightly approval remain as recorded above.
