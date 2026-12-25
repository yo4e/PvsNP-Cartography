# Local record — December 25, 2026 JST

One approved night. Base 6dce2babd1fe66841b9969e1a685a3db041babf7.
Read AGENTS, the open issues, README, protocol, barriers, prior art,
bibliography, direction, status, the prior session and the recent
commits. The previous mathematical and publication checkpoint was
062. The live research problem is #40. Earlier human and independent
AI review gates remain separate.

* **Explorer.** Tried to rule out a quartic gain. The dual quadratic
  checks plus their multiples by the field coordinate force a very
  small nonempty hyperplane section to be a 3-flat up to one point.
  The extra seventh-power check removes its affine constant.
* **Skeptic.** Tested different flag supports under the full union
  budget. The only viable flag weight is 16. Aperiodic cubics of
  weight 32, the quadratic flags and the paired-flat case require
  different arguments. A separate branch investigated low coefficient
  ranks and orbit counts. These exclusions are not prerequisites for
  checking a witness.
* **Experimentalist.** In the remaining shape, two searches produced
  pinned solutions. One exploited three outside bins of sizes 3,6,6
  after puncturing blocks. The other matched moments on 5,5,6.
  A smaller inverse support was then recovered by shifting on the
  flag. [Search accounting](discovery.md#reproduction-and-limits)
  and [other runs](finite.md) record the stopping rules and denominators.
* **Verifier.** Recomputed the quotient on the whole 14-bit cube,
  then used a second arithmetic path for the sparse moments. Tested
  pin values, free shifts and coefficient perturbations as described
  in the [review](barrier-audit.md). Checked the 1970 classification
  through a later statement and separated the strict endpoint.
* **Continue.** The first hit suggested extension by zero. Counting
  cyclic carries gave the general subfield transfer. Solving a
  quadratic constraint before the block search then supplied four
  additional base degrees. A separate internal pass checked the
  transport proof and evaluated all forbidden moments of those tables.

The lead and parallel work used the same model lineage and shared
sources, including 062. The two searches shared the flag reduction
and field convention. Their approaches, the direct subset transform
and the code-based filters have distinct failure modes, but they do
not constitute external review.

## Reproduction

On Linux with Python 3.12.16 and g++ 14.2.0, run
`python3 -B replay.py` here. The [runner](replay.py) uses only the
standard library and a C++20 compiler. All eight Python programs
matched their saved JSON in normal and optimized modes. The C++20
build and grouped rank check passed with matching output. Each
replay required zero exit status and empty stderr. This records
local execution, with no new CI or proof-assistant acceptance.

The mathematical conclusion and remaining choices are in
[conclusion.md](conclusion.md). This session confers no permission
for another night.

## Published replay — December 25, 2026 JST

[Research commit d36af7b](https://github.com/yo4e/PvsNP-Cartography/commit/d36af7b45f30c16801b9ff5208d66d4328992630)
has parent `6dce2babd1fe66841b9969e1a685a3db041babf7` and tree
`d29e9aa004859ff4d493a5e4d83883a41c534dbe`. Main advanced without force
against the expected parent. The changed tree matched the 38 reviewed
paths. All 38 were fetched at the immutable commit, materialized in
a separate directory and matched in content, Git blob ID and SHA-256.

From the retrieved files the C++20 build passed with warnings fatal.
All eight Python checks passed in ordinary and optimized modes and the
C++ control passed. All 17 results matched the archived bytes with
exit zero and empty stderr. No GitHub Actions or Lean run is implied.

The direction of transport in the short commit title merits clarification.
The base field sits as a subfield of a larger seed field. Extend the
residual **from that subfield to the larger field** by zero, then use
the larger norm. No restriction from larger to smaller is asserted.

[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
and the [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8067747332)
were re-fetched and matched the submitted texts. The issue remains
open and earlier checkpoints are preserved. Issues 8 and 15 were
left unchanged. This follow-up records the replay only.
