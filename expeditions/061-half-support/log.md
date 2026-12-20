# Research and review record for Expedition 061

December 20, 2026 JST. The latest nightly approval request was checked
against the saved instructions and the steward's fresh response. The
local checkout and GitHub agreed at
`9579a28d46d3fef3604b286e08dc2991df33d298`.
The lead reviewed AGENTS, its required reading, the direction document,
the latest checkpoint and dated log, recent commits and open Issues
40, 15 and 8. The latter two retain separate external review gates.
Creating an unreferenced tree with the orientation tested write access.
It left the main branch untouched.

## Research choices

1. Start from 060's open growing-product question. Test the strongest
   quadratic version by dropping the product budget altogether. The
   rank-three counterexample in 059 makes an attack on the common-flat
   hypothesis necessary.
2. Count exceptional scalar components using the weight gap. The lead
   and geometry branch compared arguments for a pair of minimum words
   and the four possible words in each outside coset. This isolates
   the cross. Compatible normal spaces give the common-flat and triangle
   alternatives. The geometry branch completed the quadratic forms.
3. Recognize that 2^(b−s) is twice the minimum weight for degree s+1.
   The lead generalized to all d, checked the gap by slicing, and kept
   affine constants in the proof. For each exceptional code the top
   coefficients are alternating forms on consecutive Frobenius rows.
   This avoids assuming affine invariance of the weighted spectrum.
4. Combine rank two from 060, the new rank-three analysis, the 058
   containing-flat bound, and the scalar gap argument. Compare the
   resulting three floors. The middle one never lies strictly below
   both others. A known nested norm attains the smaller floor exactly
   one step outside the sufficient range.
5. The computation branch counted half-sized allowed sets through five
   bits by affine incidences. The lead wrote separate cubic and spectral
   controls, reviewed the census implementation, and replayed all final
   programs. The historian checked primary literature, endpoints and
   both proof files. Collaborators exchanged findings throughout.
6. The skeptical reading caught an ambiguity between an affine remainder
   and its linear part on the radical. The latter must be nonzero there
   to infer balance. We also made λG=1_A+1_A(0) explicit for an exposing
   functional which need not fix one. The counterexamples and the
   failed extension by one degree are retained in the graveyard.

The reviewers share model lineage and context. This process is internal
review. Lean and lake were unavailable on PATH. No formal verification,
external review or historical priority is claimed.

## Local replay

Python 3.12.16 and g++ 14.2.0. The lead compiled with C++20, -O3,
-pedantic, -Wall, -Wextra and -Werror, and ran each Python source
normally and with -O. All five executions exited zero with empty stderr
and matched their stored outputs byte for byte. The C++ author also
compared optimized and unoptimized builds. See [census](census.md)
and [finite checks](finite.md) for scope and commands.

| Output | SHA-256 |
|---|---|
| census-results.json | fdeee518aabdf0f3aa94c6863f079e660c9d86f5e335c0fec86401905ecf69dd |
| check_cubic-results.json | bab386c1a7efec625eddd3cfb9fb045f94590a171c28591fa506321d8466b60f |
| check_spectrum-results.json | 1a71dd15ce4deb13f566f1eb0cbf0dc7148da60385b0ea4256d6a885e8f1bfe3 |

The stopping point is the exact range and the sharp first outside
example. [Conclusion and next question](conclusion.md). This records
one approved session only.

## Publication and verification on December 20 JST

[Research commit 2c674b2](https://github.com/yo4e/PvsNP-Cartography/commit/2c674b2780be01bf0ebf46e15e1b4d3a752e4338)
has tree `d9704ceba4c6a50047bd88b0fc8d83ac761d66f4` and parent
`9579a28d46d3fef3604b286e08dc2991df33d298`. The published tree matched
the reviewed local tree. Main advanced without force against the expected
head. All 20 changed files were retrieved at this immutable commit.
Their full contents, Git blob IDs and SHA-256 values matched.

In an isolated copy of those retrieved files, the C++20 census rebuilt
at -O3 with warnings treated as errors. Both Python scripts ran normally
and with -O. All five runs exited zero with empty stderr and reproduced
the committed JSON exactly. The [Issue 40 replay record](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7887716541)
includes the output hashes. The updated issue body and comment were
read back and matched. Issue 40 remains open with the earlier checkpoints
retained. Issues 8 and 15 were unchanged. This follow-up changes only
the two logs. No publication blocker remains.
