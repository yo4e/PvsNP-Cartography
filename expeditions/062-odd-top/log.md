# Expedition 062 — research and review record

One approved December 22 night, crossing midnight into December 23,
2026 JST. Initial main and local checkout both at
`38aa8ecd90e6e3ad6f56c96df49ee1e3d3883e90`. The nightly instruction,
AGENTS, required reading, research direction, recent commits,
December 20 checkpoint and log, and open Issues 40, 15 and 8 were
consulted. Issue 40 set the research target. Issues 8 and 15 remain
separate review tracks. The orientation write created unreferenced
tree `a69b81c1eb1e7232f457399a3f908d81ce576c39`. No branch was
moved by the probe.

## Work and challenge sequence

* The lead separated the two branches left by 061 and reviewed
  the support, averaging and spectral arguments. A finite branch
  normalized the orbits at b=7 and checked the resulting histogram
  with a second modulus and Walsh sums. The reversed-pin example
  showed why affine translation is unsafe.
* The scalar branch derived sparse power-sum constraints and a
  paired alternating construction after considering the easier
  subfield case. The lead used interpolation on a containing
  space to turn the construction around. The first draft of the
  moment argument left weight M, where the classical classification
  cannot be used. The last Laurent coefficient excluded it.
* The finite branch checked the radical computation, carry bound,
  factorization and last coefficient. The lead rechecked the
  strict endpoint and the trace rank hypotheses, identified
  Schmidt's family and computed its minimum positive rank count.
  The scalar branch reread the converse, count and flag argument,
  catching an incorrect reference to an equation number. The lead
  checked a wider range by varying the outer extension degree.
* The geometry branch tested the odd-top heuristic, isolated the
  failure of separate support, proved a periodic replacement and
  studied quadratic flags. Review included the rank-six endpoint
  and the exterior product after quotienting by one linear form.
  The lead supplied seed and actual ambient controls and tested
  the rank count and failed examples.
* These branches share model lineage, context and results. They
  provide internal checks only. The search and theorem scopes are
  in [source-audit.md](source-audit.md). Neither Lean nor lake was
  available on PATH. There is no new formal certification.

## Local replay

The lead built the C++20 census with -O3 -Wall -Wextra -Werror.
Both Python sources ran with and without -O. All five executions
succeeded, both scalar replays matched all 17 bins, and regenerated
JSON files matched byte for byte. The [finite record](finite.md)
and [scalar census](finite-scalar.md) specify the coverage and
commands. SHA-256 values follow.

| Output | SHA-256 |
|---|---|
| parity.json | a8048aabfd59abf47e0c14a0c8638b60863700307ee573d9cd2038f02ede2d0b |
| finite-scalar.json | 2a1f93ed63a2128ce120d6c6f8976897a4adba170c876d7a66c5f1a9d866c5bf |

[Conclusion and next decision](conclusion.md).

## Published replay on December 23 JST

[Research commit 6b8d96d](https://github.com/yo4e/PvsNP-Cartography/commit/6b8d96dfbed9ba27a28ca226ff88f9baee6ab7ed)
has parent `38aa8ecd90e6e3ad6f56c96df49ee1e3d3883e90` and tree
`a58a15e92a6f2d4523298ea2b2b0c323d7d71380`. The tree matched the local
index. Main advanced without force against the expected head.
The commit, tree and ref were read back. All 22 changed files
were retrieved from the commit. Their contents, Git blob IDs and
SHA-256 values matched. In an isolated copy of the retrieved
files the C++20 build succeeded with warnings treated as errors.
The census and both Python sources, each Python source also
run under -O, reproduced both JSON artifacts and all 17 bins.

The revised [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-7956034079)
were retrieved and matched. Earlier checkpoints remain in the issue,
which stays open. Issues 8 and 15 are unchanged. This follow-up adds
only the two publication records. No publication blocker remains.
