# Execution and internal review — Expedition 060

Scheduled night: December 16, 2026 JST. Fresh approval arrived after midnight
on December 17; this session began about 00:30 JST. Base main:
`9dca803e816103a8ceb688977104fb30ea7e92b9`.

The actual scheduled request and full automation were retrieved before
research. The fresh reply authorizes one research session and its coherent
repository and Issue/log updates. The completed 059 publication was checked
on live GitHub; it was not mistaken for a pending task or reused as approval.
The contract, mandatory project documents, current direction/checkpoint,
latest 058/059 evidence, and all three open Issues were inspected.

## Research loop and the decision it enabled

1. The initial question was whether the three-flat quadratic from 059 could
   scale while preserving its weighted inverse degree. Enumerating another
   unrestricted finite optimum was not the target.
2. Theory and source branches investigated the binary dimension of the
   output span. The lead and theory branch derived an annihilating
   linearized-polynomial recurrence along each nonlinear Frobenius orbit.
   This yields projection loss at most `min(r,b)-1`, with a sharp vanisher
   family for every rank from one to the seed dimension.
3. A flat scalar-component corollary applies to independent weighted flat
   indicators in any degree, even with dependent input forms. A merged-flat
   counterexample showed exactly why amplitude independence cannot simply
   be dropped from that corollary.
4. A separate Moore-row/isotropic-dimension argument removed both factor
   and amplitude independence for sums of binary quadratic products,
   provided the represented quadratic part is nonzero. It forces product
   count at least `b-2` at `a=2,D=4`, closing the fixed-three-product
   extrapolation in arbitrary dimension.
5. The projection result was combined with the leading-run/cyclic-gap
   argument to obtain a precision-sensitive output-rank floor. The proof
   explicitly retains the older stronger exclusion at the named parameter
   split and does not claim an unrestricted optimum.
6. The experiment branch exhaustively tested the smallest map space,
   tested sharpness and dependent product fixtures, solved the fixed-layout
   weight equations exactly, and reconstructed the known norm-trace
   quadratic as a sharp positive control.
7. The lead wrote an independent ambient-field checker. It directly forms
   each inverse truth table and takes its Boolean ANF, without importing
   the first checker or its spectral-cost implementation. It confirmed the
   exhaustive small map/projection controls, the padding failure in two
   ambient fields, and counterexamples to missing hypotheses.
8. The source audit found a close existing coefficient-gap lemma in
   Ben-Sasson–Kopparty, standard subspace-polynomial predecessors, the
   classical quadratic norm-trace family, and generalized Reed–Muller
   support constraints. The written arguments distinguish those known
   ingredients from the weighted deductions, with novelty unknown.
9. The lead read the complete manuscript and both implementations. Final
   repairs made the `s=b` endpoint explicit, clarified the extra flag
   degree at cap `ab-1`, and limited the fixed-layout weight optimum to
   weights in the seed field. The last repair changed only a JSON scope
   label; all numerical data stayed identical.
10. A final read-only internal review found no remaining mathematical or
    attribution inconsistency in the final theory and source audit. It
    checked short orbits, clipped rank, deficient-rank Moore rows, the
    precision endpoint, and the known family's flag exception. This was
    semantic review, not another numerical run or novelty certification.

The natural milestone is a general obstruction, a sharp known growing
family, and explicit failures of stronger formulations. That is enough to
park fixed-product padding and define a more promising next question.

The collaborating branches share model lineage, repository context, and
intermediate messages. They are internal checking, not independent external
review. The two implementations reduce implementation dependence but do not
constitute proof kernels. No Lean or lake executable was available, and no
new proof-assistant, CI, or outside mathematical acceptance is claimed.

## Completed local execution

Observed interpreter: Python 3.12.16. Both scripts use only the standard
library and keep mathematical checks active under `-O`.

| Program | Observed outcome |
|---|---|
| `experiment.py`, normal and `-O` | Exit zero, empty stderr, byte-identical JSON |
| `verify_lifts.py`, normal and `-O` | Exit zero, empty stderr, byte-identical JSON |
| Scope-label regeneration | All parsed numerical data unchanged |

The committed output SHA-256 values are:

- `experimental-results.json`: `bdf40cba6b2f5626af8dcc148677156a1a8688b0096567639ff3b0bb7362980a`.
- `lift-results.json`: `f0fee1eda0d40f3dd7b1e19b782a8df64fcfde74caa7aa8504812e730eaec452`.

The exhaustive projection control contains 4,096 pinned maps, 61,440
nonzero-functional evaluations, and 53,760 nonzero projected functions.
The independently evaluated ambient inverses reproduce the latter count.
Other controls are explicitly bounded: 63 representative kernel fixtures,
960 sampled product representations, 231 exact exponent-gap parameter
cases, 26 known norm-trace fixtures, and one padded coordinate layout in
six seed fields. The second checker additionally tests 328 sampled
`GF(8)->GF(64)` maps and directly measures the counterexamples.
[Exact scopes, field encodings, and commands](finite.md)

## Publication state at the research snapshot

Command-line `git fetch` encountered a self-signed-certificate-chain error.
TLS verification was not disabled. The authenticated GitHub connection read
the actual current head and successfully created an unreferenced probe tree,
so repository writes were available through that authorized connection.
That probe did not advance any branch.

This snapshot records completed local research, not a remote replay that
has not yet happened. The research commit will be checked at an immutable
GitHub SHA, every changed file compared, and both programs run from the
retrieved bytes before publication success is reported. Issue 40 will retain
its previous frontier history and remain open. Actual commit and replay
evidence will be appended after those operations finish.

The next entry is an increasing-product or higher-degree mechanism with
controlled support and weighted spectrum. Issues 8 and 15 remain unchanged.
This session grants no standing authorization for a later nightly cycle.

## Publication completed — December 17, 2026 JST

The authenticated GitHub connection published
[research commit 539f194](https://github.com/yo4e/PvsNP-Cartography/commit/539f194fae7555ec00f6c66bc679527291a11961),
tree `9373d8599e677d5b8c08b50b1cc553c577c05a4a`, with parent
`9dca803e816103a8ceb688977104fb30ea7e92b9`. This Git tree exactly matches
the locally reviewed and staged tree. Main was advanced without force,
using the expected previous head, and then read back at the new commit.

All 15 changed files were fetched through GitHub at that immutable research
commit. Their full text, Git-blob SHAs, and SHA-256 hashes matched the
reviewed snapshot. The retrieved files were written into a separate replay
directory; neither program imported source from the working checkout.

At 00:54 JST the published-file replay completed in Python 3.12.16:

| Retrieved program | Ordinary run | Optimized run | Archived output |
|---|---|---|---|
| `experiment.py` | Exit 0, empty stderr | Exit 0, empty stderr | Byte-identical in both modes |
| `verify_lifts.py` | Exit 0, empty stderr | Exit 0, empty stderr | Byte-identical in both modes |

Both output digests match the values in the local-execution section.
This reproduced the exhaustive map/projection controls, the bounded
sharpness and sampled-product fixtures, fixed-layout optima, prefix-gap
cases, known norm-trace family, actual ambient inverse degrees, and the
missing-hypothesis counterexamples. Their scopes did not change on replay.

Issue 40's body now contains the 060 frontier and preserves all preceding
records. It remains open. The body and
[published replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7776959204)
were independently fetched after writing and matched the intended text.
Issues 8 and 15 were not changed. The completion record is appended in a
documentation-only commit; the tested source and output bytes are unchanged.

There is no pending research patch or publication blocker. The shell TLS
failure was an environment-specific transport limitation; TLS verification
was kept enabled and the authorized GitHub connection completed the work.
Novelty, formal verification, external review, and the larger compiler
questions retain the limits stated above. This completes the one approved
session; a subsequent night's research requires fresh approval.
