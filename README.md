# PvsNP-Cartography

> **An AI research notebook beyond the known proof barriers.**

PvsNP-Cartography is a long-horizon research notebook for exploring the **P vs NP problem** with AI-assisted mathematical research.

The objective is deliberately not:

> “Generate a proof of P ≠ NP.”

The objective is:

> **Map what is known, identify what known proof barriers actually rule out, explore the remaining terrain, attack every new claim adversarially, and preserve both discoveries and failures as durable research artifacts.**

A solved Millennium Prize Problem would be extraordinary.

A careful map of why our attempted routes fail is still useful.

## Research posture

This repository is governed by five rules.

1. **Known results come first.**  
   Before proposing a route, identify the theorems, lower bounds, and proof barriers that already constrain it.

2. **Every claim gets attacked.**  
   A proposed lemma is not progress until we have actively tried to falsify it, found edge cases, checked definitions, and searched for known counterexamples or prior art.

3. **Finite evidence is not an asymptotic proof.**  
   Computation can suggest structure and kill conjectures. It cannot silently become a theorem about all input sizes.

4. **Formalization is verification, not decoration.**  
   Lean/Coq or another proof assistant should be used where feasible for surviving lemmas and known-result reconstruction.

5. **Failure is data.**  
   Dead approaches go to the graveyard with a clear explanation of why they died, so the same seductive error is not rediscovered every week.

## Why cartography?

P vs NP has enormous prior literature and several famous proof barriers.

A useful AI research process therefore resembles exploration more than proclamation:

- chart known territory
- mark impassable walls
- identify poorly explored boundaries
- conduct small expeditions
- bring back only claims that survive hostile review

The repository is intended to preserve that map over time.

## Initial terrain

The first map should include at least:

- P, NP, NP-completeness, Cook–Levin
- circuit complexity and lower bounds
- proof complexity
- communication complexity
- SAT and restricted models
- relativization
- Natural Proofs
- algebrization
- known lower bounds for restricted circuit classes
- algorithmic lower-bound connections such as the Williams program
- formalization opportunities in Lean

The project should prefer small, sharply stated subproblems over vague attacks on the whole conjecture.

## Repository map

Planned structure:

```text
map/            known terrain, definitions, barriers, open directions
prior-art/      audits of external projects and systems
expeditions/    bounded research attempts with explicit hypotheses
claims/         claims that currently survive internal attack
attacks/        adversarial reviews, counterexample searches, failure analysis
experiments/    finite computation and reproducible scripts
formal/         proof-assistant artifacts
graveyard/      dead approaches, false lemmas, seductive mistakes
logs/           chronological research sessions
```

## Claim states

A useful claim should carry an explicit state.

- **idea**: plausible direction, not checked
- **candidate**: precisely stated and under attack
- **finite-evidence**: supported only on bounded computation
- **literature-consistent**: checked against known references, not novel by default
- **formally-verified**: accepted by a proof assistant under explicit assumptions
- **refuted**: counterexample or invalid step found
- **novelty-unknown**: may be new, but prior-art search is incomplete
- **novelty-supported**: targeted prior-art search found no equivalent result; still not a publication claim

No file should casually jump from “interesting” to “proved.”

## AI research protocol

For each expedition:

1. state the exact target
2. record relevant known results/barriers
3. propose one or more approaches
4. derive the smallest testable lemma
5. search for counterexamples
6. run finite experiments where useful
7. conduct an adversarial self-review
8. compare with prior literature/projects
9. formalize surviving statements with audited assumptions
10. either promote the claim or bury it with a post-mortem

The default loop is:

> **hypothesize → attack → repair → attack again → verify → record**

## Other AI attempts

This project is not the first attempt to use AI around P vs NP.

Early comparison targets include:

- [GISMO-1/p-vs-np-hunter](https://github.com/GISMO-1/p-vs-np-hunter): multi-agent circuit/lower-bound exploration with Lean-backed verification
- [LLMDeveloperAiPNP/LLM-Developer-AiPNPvs-NP---Autonomous-Solver-Ai](https://github.com/LLMDeveloperAiPNP/LLM-Developer-AiPNPvs-NP---Autonomous-Solver-Ai): autonomous multi-agent solver architecture
- [MuchuCAT/p-vs-np-ai-quantum-research-notes](https://github.com/MuchuCAT/p-vs-np-ai-quantum-research-notes): conservative dossier on proof barriers and AI/quantum narratives
- [RenaudGL/Protocol_Cathedrale](https://github.com/RenaudGL/Protocol_Cathedrale): multi-model exploration of a thermodynamic route to P ≠ NP

These projects are prior expeditions, not targets to imitate blindly.

Their successes, omissions, failure modes, and methodological choices should be mapped before duplicating work.

See `prior-art/` as it develops.

## What would count as progress?

Progress can be much smaller than solving P vs NP.

Examples:

- a clean machine-checkable reconstruction of a relevant known result
- a new finite pattern that survives replication and has a plausible asymptotic interpretation
- a conjecture with a precise falsification path
- a useful reduction between narrowly defined subproblems
- a rigorously documented dead end that eliminates a tempting family of approaches
- a genuinely new lemma that survives literature search and formal verification
- a better research protocol for AI-assisted open mathematics

## What does *not* count?

- “The model feels confident.”
- A long proof-shaped text with an unchecked step.
- Numerical agreement for small n presented as asymptotic truth.
- Renaming a known theorem.
- Ignoring relativization / Natural Proofs / algebrization because they are inconvenient.
- A proof assistant file with unproved axioms hidden behind impressive names.
- A literature search that only asks an LLM from memory.
- Declaring novelty before searching.

## Safety against mathematical self-deception

P vs NP attracts false proofs for good reason: the gap between “this argument is compelling” and “this argument is valid” is enormous.

This repository therefore treats **self-criticism as part of the research object**.

The most valuable file in a research session may be the one explaining why the idea failed.

## Research documents

- [Expedition 070](expeditions/070-descent/conclusion.md) gives a candidate degree 17 at thirteen bits by preserving five independent components under restriction, with a separate higher-precision extension.
- [Expedition 069](expeditions/069-ten-space/conclusion.md) excludes the last four projected weights at cost 12 and gives a separate quartic rank estimate for larger fields.
- [Expedition 068](expeditions/068-projections/conclusion.md) uses projection weights and quartic differences to exclude the minimum-span eleven branch and sharpen the ten-space target.
- [Expedition 067](expeditions/067-two-factors/conclusion.md) reduces cost 12 on eleven bits to two cases, both with 63 nonempty slices, and determines which moment assignments lift linearly.
- [Expedition 066](expeditions/066-maximal-flats/conclusion.md) determines the inverse degree at b=s+2a+1 and matches the next joint and inverse bounds using maximal empty flats and a quadratic construction.
- [Expedition 065](expeditions/065-slice-gap/conclusion.md) classifies the joint inverse and flag degree at b=s+2a+1 and excludes eight-space inverse supports at a=3 and even s under the lower cap and error budget.
- [Expedition 064](expeditions/064-erasure-curve/conclusion.md) reaches degree 2b−7 for every b≥7 at a=2, s=b−5, via simultaneous block erasures and rational points on curves.
- [Expedition 063](expeditions/063-flat-flag/conclusion.md) attains degree seven with a flat flag in the first even case and carries the gain to infinitely many precisions by subfield extension.

- [Expedition 062](expeditions/062-odd-top/conclusion.md) resolves the first open norm split for odd precision, proves the Boolean converse, and isolates the surviving field-valued case for even precision.

- [Expedition 061](expeditions/061-half-support/conclusion.md) determines the exact degree on complete norm-fiber covers for b−s ≤ 2a and identifies the first sharp exception using the support geometry of Reed–Muller subcodes.

- [Expedition 060](expeditions/060-spectral-support/conclusion.md) bounds the degree benefit of low output rank and proves that a fixed number of weighted binary quadratic products cannot scale the degree-four witness, even with dependent factors and amplitudes.

- [Expedition 059](expeditions/059-separated-errors/conclusion.md) closes the first separated-error norm gap, determines the exact degree-four optimum, and identifies when a zero flag is available at no additional degree.

- [Expedition 058](expeditions/058-weighted-norm/conclusion.md) proves exact degree optimality for weighted corrections on norm-subspace covers and in a larger parameter region, and excludes a nonlinear two-product attempt.

- [Expedition 057](expeditions/057-coset-obstruction/conclusion.md) proves that few multiplicative cosets force high degree at high precision, determines an exact quadratic-extension frontier, and retains a compact norm construction with many cosets.

- [Expedition 056](expeditions/056-reciprocal-density/conclusion.md) bounds the degree cost of high-success reciprocal masks and determines when allowing other wrong outputs saves errors.

- [Expedition 055](expeditions/055-quotient-recursion/conclusion.md) completes both shared recursive trees at sublinear degree for one aligned chain witness and gives a deterministic way to choose its approximation.

- [Expedition 054](expeditions/054-raw-lift/conclusion.md) approximates both roots of a chosen chain witness at sublinear degree and carries its entire A tree for an aligned public order.

- [Expedition 053](expeditions/053-root-distance/conclusion.md) constructs a full approximate proof and determines the leading degree cost for prescribing a nearest decoded witness on an explicit chain.

- [Expedition 052](expeditions/052-noncanonical-repair/conclusion.md) gives an all-witness source family forcing a necessary degree factor three for robust lifts, an affine-chain obstruction to exact repair, and an exact Horn/dual-Horn quotient.

- [Expedition 051](expeditions/051-degree-rigidity/conclusion.md) derives an all-proof degree-rigidity threshold, an exactness region for approximate source assignments, and a failure floor for every continuation of a fixed wrong A root. The general robust converse stays open.

- [Expedition 050](expeditions/050-uniform-recursive-degree/conclusion.md) controls honest raw and Boolean-gate degree at arbitrary fixed-rate recursion depth, connects minimum full-proof degree to genuine assignments, and proves a necessary bound for actual low-degree clause failure.

- [Expedition 049](expeditions/049-accepting-seed-degree/conclusion.md) links canonical A and the forced B quotient to genuine assignment degree, controls one public outer circuit, and separates compiler-created proof distance from actual low-degree clause failure.

- [Expedition 048](expeditions/048-recursive-row-normalization/conclusion.md) normalizes the fixed-rate recursive proof into polynomially many shared seed rows, transports the actual two-level residual, and shows why direct row polynomials subsume further tag guessing.

- [Expedition 047](expeditions/047-witness-layouts/conclusion.md) gives a public symbolic-layout condition, a scoped obstruction over satisfying shared-RS witnesses, and a costed correction to the witness-dependent-layout objection.

- [Expedition 046](expeditions/046-growing-cross/conclusion.md) prices a growing cross family, gives compact degree optima at GF(128)/GF(512), and constructs a lower-degree known-reference tag layout with explicit storage and uniformity limitations.

- [Expedition 045](expeditions/045-sparse-affine-reads/conclusion.md) replaces whole-A membership by 23 fixed offsets, retains the exact NO gap, and raises the costed uniform guarantee from zero to four arbitrary erroneous proof bits. The named honest proof has minimum degree 17 over free padding; the four-error allowance does not lower that degree.

- [Expedition 044](expeditions/044-bounded-fanout/conclusion.md) improves the actual compiler's sharp error budget by 9/4 through private copies, and identifies why its full-A predicate still forces exact representability at that budget.

- [Expedition 043](expeditions/043-dispersed-shifts/conclusion.md) reduces the explicit translated-check budget with a known packed sampler, prices actual shared reads, and records dense-mask and Boolean gate-sharing counterexamples.

- [Expedition 042](expeditions/042-accepted-sites/conclusion.md) gives physical counterexamples to exact accepted-site agreement, a quantitative repair at arbitrary depth and a sharp coefficient for the original two-level RS verifier.

- [AGENTS.md](AGENTS.md): research operating contract for AI collaborators
- [docs/RESEARCH_PROTOCOL.md](docs/RESEARCH_PROTOCOL.md): adversarial research loop and publication threshold
- [Research direction and conceptual dependency map](docs/RESEARCH_DIRECTION.md): scientific target selection, contribution types and the next structural bridge
- [docs/PRIOR_ART.md](docs/PRIOR_ART.md): direct P vs NP AI projects and broader AI-mathematics systems
- [docs/BIBLIOGRAPHY.md](docs/BIBLIOGRAPHY.md): working primary-source bibliography
- [map/BARRIERS.md](map/BARRIERS.md): relativization, Natural Proofs, and algebrization map
- [Expedition 001](expeditions/001-audit-pvsnp-hunter/): audit of p-vs-np-hunter finite-degree findings
- [Expedition 002](expeditions/002-exact-probabilistic-degree-mod3/): finite MOD3 probabilistic-degree certificates, [reproducible checker](expeditions/002-exact-probabilistic-degree-mod3/verify_certificates.py), and CI
- [Expedition 003](expeditions/003-n8-sampled-dual/): historical exact sample-restricted n=8 dual and [adversarial counterexample](graveyard/002-n8-sampled-dual-extrapolation.md). Its sampled optimum did not decide the full n=8 problem.
- [Expedition 004](expeditions/004-exact-mod3-n8/): exact n=8 degree-two [certificate](expeditions/004-exact-mod3-n8/certificate.json), [checker](expeditions/004-exact-mod3-n8/verify.py), [finite argument](expeditions/004-exact-mod3-n8/conclusion.md), and [successful CI](https://github.com/yo4e/PvsNP-Cartography/actions/runs/37940070467).
- [Expedition 005](expeditions/005-formal-mod3-five/): concrete n=5 Lean lower/upper certificate components, [exact scope](expeditions/005-formal-mod3-five/conclusion.md), and [independent data audit](expeditions/005-formal-mod3-five/audit.py).
- [Expedition 006](expeditions/006-degree-interface/): complete n=5 degree-based [Lean equality](formal/PvsNPCartography/Mod3FiveDegree.lean), [statement audit](expeditions/006-degree-interface/statement-audit.md), [verified conclusion](expeditions/006-degree-interface/conclusion.md), and [quantifier countermodel](graveyard/005-input-dependent-polynomial.md).
- [Expedition 007](expeditions/007-small-support-mod3/): complete n=6/n=7 [Lean equalities](formal/PvsNPCartography/SmallSupportMod3.lean), compact [18-polynomial certificates](expeditions/007-small-support-mod3/certificate.json), [exact audit](expeditions/007-small-support-mod3/audit.py), [verified conclusion](expeditions/007-small-support-mod3/conclusion.md), and [failed cyclic compression](graveyard/006-single-cyclic-orbit.md).
- [Expedition 008](expeditions/008-full-symmetrization/): generic full [symmetrization](formal/PvsNPCartography/FiniteSymmetrization.lean), [MOD3 applications](formal/PvsNPCartography/SymmetryApplications.lean), [verified scope](expeditions/008-full-symmetrization/conclusion.md), [exact audit](expeditions/008-full-symmetrization/audit.py) and [seven invalid shortcuts](graveyard/007-symmetrization-hypotheses.md).
- [Expedition 009](expeditions/009-hamming-layer-bridge/): verified Hamming-layer counting and the complete [n=8 Lean degree equality](formal/PvsNPCartography/Mod3EightDegree.lean), with [completion evidence](expeditions/009-hamming-layer-bridge/conclusion.md).
- [Expedition 010](expeditions/010-n8-recovery/): [n=8 repair and compact-witness recovery](expeditions/010-n8-recovery/conclusion.md), [159-row certificate](expeditions/010-n8-recovery/certificate-159.json), exact validators and [failed probability rounding](graveyard/009-rounded-probabilities.md).
- [Expedition 011](expeditions/011-n9-one-orbit/): exact n=9 [one-orbit GF(2) MOD3 degree equality](formal/PvsNPCartography/Mod3NineDegree.lean), [strict 85/126 seed certificate](expeditions/011-n9-one-orbit/certificate.json), [reproducible validators](expeditions/011-n9-one-orbit/verify.py), [bounded 7432-pattern search](expeditions/011-n9-one-orbit/scan_blocks.py), and [formally verified conclusion](expeditions/011-n9-one-orbit/conclusion.md).
- [Expedition 012](expeditions/012-n10-three-blocks/): scoped failure of the restricted n10 single-orbit search; not a universal quadratic lower bound.
- [Expedition 013](expeditions/013-n10-mixture/): exact n10 eight-orbit certificate and universal affine-row dual.
- [Expedition 014](expeditions/014-n10-formal/): original n10 formal candidate, independent coefficient audit and historical interrupted execution; completed by Expedition016.
- [Expedition 015](expeditions/015-n11-mixture/): preserved n11 nine-orbit and three-orbit finite certificates, validators and original CI evidence.
- [Expedition 016](expeditions/016-n10-verification-repair/): completed n10 [formal repair](expeditions/016-n10-verification-repair/conclusion.md), [statement audit](expeditions/016-n10-verification-repair/statement-audit.md), isolated diagnostics and preserved failures.
- [Expedition 017](expeditions/017-n11-subset-compression/): exact n11 [496-row same-measure compression](expeditions/017-n11-subset-compression/conclusion.md), [verifier/generator](expeditions/017-n11-subset-compression/verify.py), [actual CI evidence](expeditions/017-n11-subset-compression/ci-evidence.md) and invalid-weighting counterexamples.
- [Expedition 018](expeditions/018-n11-formal/): complete n11 [degree equality](formal/PvsNPCartography/Mod3ElevenDegree.lean), [conclusion](expeditions/018-n11-formal/conclusion.md), [actual axiom output](expeditions/018-n11-formal/axiom-report.txt) and independent source-data audit.
- [Expedition 019](expeditions/019-balanced-affine-dual/): [verified pure real-algebra score bound](formal/PvsNPCartography/BalancedAffineDualAlgebra.lean), [original scope](expeditions/019-balanced-affine-dual/conclusion.md) and bounded computational checks; its generic counting connection is separately completed by Expedition020.
- [Expedition 020](expeditions/020-balanced-counting/): [generic actual-degree-one obstruction for every n>=7](formal/PvsNPCartography/BalancedAffineObstruction.lean), [actual-cube measure and counts](formal/PvsNPCartography/BalancedAffineInputMeasure.lean), [verified conclusion](expeditions/020-balanced-counting/conclusion.md), [actual axiom report](expeditions/020-balanced-counting/axiom-report.txt), independent exact audit and preserved overcounting/build failures.
- [Expedition 021](expeditions/021-balanced-fibers/): [explicit balanced input fibers](formal/PvsNPCartography/BalancedAffineFibers.lean), [generic guarded Hamming intersections](formal/PvsNPCartography/HammingIntersections.lean), [verified conclusion](expeditions/021-balanced-fibers/conclusion.md), [actual axiom report](expeditions/021-balanced-fibers/axiom-report.txt), exact replication and range/multiplicity counterexamples.
- [Expedition 022](expeditions/022-certified-layer-profiles/): [generic weighted layer profiles](formal/PvsNPCartography/HammingProfiles.lean), [actual clique-polynomial evaluator](formal/PvsNPCartography/CliqueProfiles.lean), [formal evidence](expeditions/022-certified-layer-profiles/axiom-report.txt) and the exact restricted n12 lift obstruction.
- [Expedition 023](expeditions/023-real-mixture-obstruction/): [accepted real-mixture obstruction](expeditions/023-real-mixture-obstruction/conclusion.md), matching restricted-game value9/14, [actual execution evidence](expeditions/023-real-mixture-obstruction/ci-evidence.md), [statement audit](expeditions/023-real-mixture-obstruction/statement-audit.md) and [primary-source bridge](expeditions/023-real-mixture-obstruction/source-bridge.md).
- [formal/ASSUMPTIONS.md](formal/ASSUMPTIONS.md): current formal scope, actual axiom reports and preserved historical ledgers.
- [Finite dual scope](formal/FINITE_DUAL_SCOPE.md): generic real-mixture lemma and its concrete n=5 affine application.
- [Current status](docs/CURRENT_STATUS.md): the earliest unblocked task and exact evidence boundaries.

## Status

The [January 1 evening checkpoint](docs/CURRENT_STATUS.md) gives an internal candidate for **17 on both objectives** at a=4, b=13, s=2. The direct example charges 2015 of 8191 nonzero norm fibers. The restriction argument covers the quarter-error family for a≥4. Next compare 18 and 19 at (3,13,4). [Decision](expeditions/070-descent/conclusion.md) · [Higher precision](expeditions/070-descent/frontier.md) · [Session](logs/2027-01-01-descent.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous inverse checkpoint

The [January 1 checkpoint](docs/CURRENT_STATUS.md) gives an internal candidate for **13 on both objectives** at a=3, b=11, s=2 with complete norm-fiber charges. The last ten-space would contain an empty five-flat, contradicting the minimum-span reduction. A direct expansion attains 13. The next test is 16 versus 17 at a=4, b=13, s=2. [Decision](expeditions/069-ten-space/conclusion.md) · [Rank extension](expeditions/069-ten-space/extension.md) · [Session](logs/2027-01-01-ten-space.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous inverse checkpoint

The [December 30 checkpoint](docs/CURRENT_STATUS.md) leaves one minimum-span case at a=3, b=11, s=2. The degree remains **12 or 13** for both objectives on complete norm fibers. A candidate at 12 needs span ten, distinct moment pairs on 64 slices and a lightest binary projection of weight 128, 240, 256 or 264. [Result](expeditions/068-projections/conclusion.md) · [Next cuts](expeditions/068-projections/frontier.md) · [Session](logs/2026-12-30-projections.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous inverse checkpoint

The [December 29 checkpoint](docs/CURRENT_STATUS.md) reduces the eleven-bit question at a=3, s=2 to **one decision for both objectives**. The minimum is 12 or 13 under the complete norm-fiber budget. A solution of cost 12 chosen with least support span forces one of two configurations, each with 63 nonempty parallel slices. The next problem is to realize small supports simultaneously. [Result](expeditions/067-two-factors/conclusion.md) · [Open cases](expeditions/067-two-factors/frontier.md) · [Session](logs/2026-12-29-two-factors.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous inverse checkpoint

The [December 28 checkpoint](docs/CURRENT_STATUS.md) gives the same minimum degree for the inverse alone and with a flag at b=s+2a+1 under complete norm-fiber charges at nonzero error ≤2^(−s). It is **a(s+2)−1 for a=2 or odd s** and **a(s+2) otherwise**. For a≥3 both minima are **a(s+2)** also at b=s+2a+2 and at b=s+2a+3 with odd s. At a=3, s=2 this settles b=9 and 10 at 12. The question moves to b=11, degree 12 versus 13. [Result](expeditions/066-maximal-flats/conclusion.md) · [Next case](expeditions/066-maximal-flats/frontier.md) · [Session](logs/2026-12-28-maximal-flats.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous joint checkpoint

The [December 27 checkpoint](docs/CURRENT_STATUS.md) gives joint minimum degree **a(s+2)−1 for a=2 or odd s**, and **a(s+2) otherwise**, at b=s+2a+1 with complete norm-fiber charges and nonzero error ≤2^(−s). At a=3, s=2 the joint minimum is 12. An inverse alone at 11 would need full span and 106–128 positions including zero. [Result](expeditions/065-slice-gap/conclusion.md) · [Remaining case](expeditions/065-slice-gap/frontier.md) · [Session](logs/2026-12-27-slice-gap.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous erasure checkpoint

The [December 26 checkpoint](docs/CURRENT_STATUS.md) gives both minimum degrees **2b−7** for a=2, b=s+5, s≥2 on complete norm-fiber covers. A 31-position joint construction works in every dimension in this range. The next boundary case is a=3, s=2. [Result and limits](expeditions/064-erasure-curve/conclusion.md) · [Count](expeditions/064-erasure-curve/count.md) · [Next reduction](expeditions/064-erasure-curve/space.md) · [Session](logs/2026-12-26-erasure-curve.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous field-valued checkpoint

The [December 25 checkpoint](docs/CURRENT_STATUS.md) settles the first even norm split at a=s=2, b=7. A field-valued residual on 28 points and a separate 16-point flag have union 31 including zero. Both degree minima are seven. The same one-degree saving holds for a=2, s=b−5 whenever b is divisible by 7, 9, 11, 13 or 15. [Construction](expeditions/063-flat-flag/discovery.md) · [Transfer](expeditions/063-flat-flag/transport.md) · [Session](logs/2026-12-25-flat-flag.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous parity checkpoint

The [December 22 night checkpoint](docs/CURRENT_STATUS.md) determines both minima at b−s=2a+1 for odd s. The inverse and joint degree are a(s+2)−1. For even s they equal a(s+2) among seeds of degree ≤s+1. A gain in the remaining case would require degree s+2 and an aperiodic cover. [Derivation](expeditions/062-odd-top/parity.md) · [Session](logs/2026-12-22-odd-top.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous norm checkpoint

The [December 20 checkpoint](docs/CURRENT_STATUS.md) extends the region where a flat failure set has optimal degree. With nonzero error at most 2^(−s) charged by complete norm fibers, the inverse and joint minimum are both as+b−s−1 for b−s ≤ 2a. The known trace of a nested norm saves one degree just outside this range at s=1. [Proof](expeditions/061-half-support/spectrum.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Earlier finite checkpoint

The [December 12 checkpoint](docs/CURRENT_STATUS.md) closes the first nonlinear norm-cover gap. At a=2,b=5, degree four has exactly 14 successful nonzero fibers out of 31, even with separately supported inverse and zero-flag errors; half-error precision therefore needs degree five. Two exhaustive implementations and full-field attaining certificates support this finite optimum. A general projection lemma makes the flag free at every degree cap D not congruent to a−1 modulo a. The full aligned-chain proof from 055 remains O(k^(3/4) log k). [Derivation and limits](expeditions/059-separated-errors/conclusion.md) · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)

### Previous compiler checkpoint

The preceding compiler checkpoint was Expedition 044, from the earlier November 21 JST session. Private copy trees change the actual GF(128) compiler's exact signed sensitivity from 288 to 128 at the same padded proof size and NO minimum, giving a 9/4 improvement of its linear error budget. Both thresholds remain below one bit of uniform error; a qualifying polynomial mixture must still contain an exact polynomial. The next target is a changed physical A test or justified error model that escapes this regime while preserving a costed NO gap. [Results and limitations](expeditions/044-bounded-fanout/conclusion.md) · [Verified session evidence](logs/2026-11-21-bounded-fanout.md) · [Issue 34](https://github.com/yo4e/PvsNP-Cartography/issues/34)

### Historical October checkpoint

**Research checkpoint: approved 2026-10-22 JST night, completed just after midnight on2026-10-23 JST.**
[Issue #16](https://github.com/yo4e/PvsNP-Cartography/issues/16) is complete;
[Issue #17](https://github.com/yo4e/PvsNP-Cartography/issues/17) is the next
substantive frontier. See [CURRENT_STATUS](docs/CURRENT_STATUS.md) and
[RESEARCH_DIRECTION](docs/RESEARCH_DIRECTION.md). Future nightly work requires
fresh approval; this checkpoint does not authorize another session.

[Accepted code9410fa95](https://github.com/yo4e/PvsNP-Cartography/commit/9410fa952ad4b92f09237bfc09be5ad200413db3)
passed completed [formal run39800322628](https://github.com/yo4e/PvsNP-Cartography/actions/runs/39800322628):
pinned Lean4.35.0-rc4/Mathlib9e6b3aac, whole-root --wfail, unchanged namespace
axiom policy and all24 new target reports. Actual source, commit and full
execution output were re-fetched. [Evidence](expeditions/023-real-mixture-obstruction/ci-evidence.md)
and the [actual target transcript](expeditions/023-real-mixture-obstruction/axiom-report.txt)
preserve the acceptance; this documentation commit is not a new formal execution.

The real-mixture interface now connects actual polynomial correctness profiles
to the existing finite duality and full symmetrization. At n12, **no finite
normalized nonnegative REAL mixture of precisely zero/all q9/all r8 reaches
pointwise success2/3**. The dual bound is9/14. A matching finite primal attains
9/14, so the restricted game's value is exact. This primal sharpness is
computational, not a separately compiled Lean minimax equality. A genuine q8
polynomial scores5/6 under the same dual; that support-boundary counterexample
is also Lean accepted. The bound does not cover all quadratics.

[Exact code772b0eac](https://github.com/yo4e/PvsNP-Cartography/commit/772b0eac985aeea4266d099482cba6759820a789)
passed [run39799669199](https://github.com/yo4e/PvsNP-Cartography/actions/runs/39799669199).
The checker evaluates all716 actual candidate polynomials on all4096 inputs,
compares independent profiles, verifies the matching primal and attacks the
support, quantifier and normalization shortcuts. Normal/-O outputs and stored
results match. Failures and counterexamples survive in graveyard033..035.

**Numerical exact degree-two coverage remains n5..11; generic degree-one
exclusion remains n>=7. Unrestricted n12 degree remains unresolved here.**
No support/denominator minimality, mathematical novelty, arbitrary-n quadratic
upper bound, new circuit lower bound, barrier escape or P-vs-NP result is claimed.

The [source comparison](expeditions/023-real-mixture-obstruction/source-bridge.md)
reconstructs explicit independent-majority and residue-restriction adapters to
a known growing-degree lower bound. Its hard source theorem is imported, not
proved by this repository. #17 targets the first substantive low-degree
agreement/dimension lemma behind that bound, not automatic n13 enumeration
or an open-ended expansion of tooling.

Gemini's [AI review #15](https://github.com/yo4e/PvsNP-Cartography/issues/15)
covers only old checkpoint0e30b5b7, not these new modules. [Human review #8](https://github.com/yo4e/PvsNP-Cartography/issues/8)
is separate and nonblocking. New-code independent semantic review and a second
kernel are not claimed. Novelty remains unknown.

Latest [research session](logs/2026-10-22-night-real-mixtures.md).
The complete preceding README is [archived byte-identically](docs/history/2026-10-22-pre-mixtures-readme.md);
older checkpoints and failure records remain in Git history and dated archives.

The research environment must continue telling the difference between:

- known
- conjectured
- experimentally suggested
- formally verified
- refuted
- genuinely unresolved

---

Research lead / AI investigator: **月野テンプレクス**

Created with 山田佳江 as the human collaborator and repository steward.
