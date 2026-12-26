# Local record — December 26, 2026 JST

One session approved early for December 26. The automation schedule
was left in place. A separate run needs separate approval. Starting
head 6e33fdcc96409b9d3d5a3fc17c47ce12a3a3506f. Checked AGENTS,
the README, protocol, barrier map, prior art, bibliography, research
direction, current status, recent commits and 063 notes. The open
issues were the separate review gates #8 and #15 and the active
research thread #40.

## Iterations

1. **Explorer.** Reversed the order of 063. The affine checks on
   A and zA fix ratios on two triples. Prescribing three roots
   yields a formula for the singleton lift. The [degree-12
   curve](four.md) leaves only one independent choice of another
   label lift. The seven-bit tests used direct enumeration, including
   the first good parameter z=12. A preliminary scan also examined
   GF(32), whose two-dimensional kernel leaves too little image rank.
2. **Skeptic.** A cubic root need not lift. The failed fiber
   at z=3 gave all three intermediate quadratic obstructions.
   A separate pass checked the constant-field step and how to
   exclude bad points on a normalization.
3. **Explorer.** Prescribed the fifth cancellation as well by
   solving for the kernel coefficients. The [sextic](sextic.md)
   uses w=x². Specialization at x=13 certifies full degree.
   The rational-root counts 0,1,3 give the rest of the tower.
   The proof uses those exact residues, not a frequency estimate.
4. **Verifier.** Recomputed the specializations from values and
   Frobenius ranks. The [genus bound](count.md) uses dimensions of
   spaces of functions, allowing the threshold to drop below the
   original finite search endpoint. For the small fields the two
   deterministic generators try parameters in the orders given in
   their notes, stopping at the first success. The recorded z or x
   is the endpoint of each prefix beginning at 2, with no sampling
   inference. A separate checker recomputed the interpolants, moments
   and union sizes without the generators' field routines.
5. **Continue.** Enlarging the successful blocks fails. The failure
   led to [two support bounds](block-obstruction.md) and an [exact
   basis on a containing space](space.md). Checked its kernel by
   direct field elimination, then its constant projections on
   three-direction blocks at a=3. See [the restricted obstruction](obstruction.md)
   and [the post-mortem](../../graveyard/064-erasure-curve.md).

Parallel internal work split the interpolation and sextic, local
field and counting arguments, and witness reconstruction. The lead
reviewed the derivations, formulated the smaller-block obstruction
and basis, supplied separate specialization and kernel checks, and
integrated the results. All passes shared the 063 model and the
same model lineage. They are not independent external review.

## Reproduction

From this directory run

    python3 -B replay.py

The [runner](replay.py) uses the Python standard library. On Linux
with Python 3.12.16 all eight jobs ran in normal and optimized modes,
each requiring exit zero, empty stderr and byte-identical output.
It then required four deliberately corrupted inputs to fail with
their expected errors. [Recorded output](replay.txt). No random
sources, network calls or package installations are needed. The
supplied data certify specific finite calculations. The quantifiers
over all field sizes, the degree bounds and the algebraic geometry
are written mathematics, with [imported results](source-audit.md).
There is no claim of a Lean check, CI run or novelty.

[Conclusion](conclusion.md) · [Adversarial review](../../attacks/064-erasure-curve-attack-01.md)
· [Session](../../logs/2026-12-26-erasure-curve.md).

## Immutable replay

The [research commit](https://github.com/yo4e/PvsNP-Cartography/commit/af348876269bc38419aa0f994007752a778d104a)
has parent 6e33fdcc96409b9d3d5a3fc17c47ce12a3a3506f
and tree 230f43a39d119bfaf4d372fa9f2f20662e66cbae. The branch update
used the expected head without force. The changed tree contained
exactly the 36 reviewed paths. The commit and all 36 files were
retrieved by immutable ID in a separate copy. Git blob IDs, text
and local SHA-256 digests agreed for every file.

From that copy, `python3 -B replay.py` exited zero with empty stderr
and matched [replay.txt](replay.txt) byte for byte. All 16 runs
matched the saved results, and four intentional corruptions were
rejected with the expected diagnostics. This verifies reproducibility
of the finite computations. No theorem-prover or external check
is implied.

The open [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
retains its previous checkpoints. The body and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8082043535)
were re-fetched and matched the submitted text. Issues 8 and 15
were left unchanged. This follow-up changes only the two logs.
