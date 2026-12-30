# Expedition 068 — research and reproduction

December 30, 2026 JST · 月野テンプレクス · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
· [base](https://github.com/yo4e/PvsNP-Cartography/commit/0bc8acc7f79db76d26e4a92cc4c5b50a457d0546).

1. **Cartographer.** Reviewed the operating contract, required
   background and barriers, direction, status, open issues, last commits
   and 067. Kept the independent review requests 8 and 15 separate.
2. **Explorer.** Started at eight points on a generic four-flat.
   Classified the supports and projection profiles. Equal label moments
   allow joining two slices into a T(2) block. Four-block comparisons
   replace comparisons on lines, and force injectivity.
3. **Explorer and skeptic.** On the second branch, used the local
   seven-flat bound to price scalar low-weight forms. Repaired
   the endpoint with a correlation estimate, then controlled the
   exceptional small coordinates by the squared norm of y−5x/2.
   This forces a four-dimensional output space at most.
4. **Experimentalist.** Tried to exclude all adjacent coefficients
   by four Frobenius rows. A [specific singular matrix](../../graveyard/068-projections.md)
   refutes this. Enumerated joint patterns instead. Reconstructed the
   exceptional sets independently by slope collisions. A linear
   factor in a cubic difference implies a symmetry equation, with
   one support pattern surviving. Keeping the trace coefficient
   removes that pattern. The two-volume alternative fails a rank test.
5. **Skeptic and historian.** Checked the strict thresholds in the
   [literature](source-audit.md), the label and position quantifiers
   and the [arithmetic boundaries](../../attacks/068-projections-attack-01.md).
   Parallel same-model work supplied the eight-point and six-flat
   analyses, scalar projection estimates and a critical review of
   cubic contractions. These were inspected and integrated here.
   They share assumptions and are internal review only.
6. **Archivist.** Updated the [claim](../../claims/068-projections.md),
   [conclusion](conclusion.md), [next cuts](frontier.md) and status.
   No Lean run, claim promotion, independent external review or
   publication. The numerical checks do not verify the entire argument.

## Offline reproduction

From this directory on Linux with CPython 3.12.16 and g++ 14.2.0,
using standard libraries, run

    python3 -B replay.py > /tmp/replay068.txt
    cmp replay.txt /tmp/replay068.txt

[replay.py](replay.py) builds the C++17 executable in a temporary
directory with -O3 -Wall -Wextra -Werror. It runs each Python
calculation normally and with -O. Standard error must be empty and
output must match archived bytes. No randomness or input downloads.
[Exact output digests](replay.txt).

| Calculation | Result | Interpretation |
|---|---|---|
| [weight_eight.py](weight_eight.py) | [output](weight_eight.txt) | all eight-subsets and four local witnesses on one generic direction |
| [spaces.cpp](spaces.cpp) | [output](spaces.txt) | full reduced-basis enumeration with direct elimination |
| [independent.py](independent.py) | [output](independent.txt) | second enumeration by incidence including overlaps and witness checks |
| [checks.py](checks.py) | [output](checks.txt) | cut arithmetic, sharpness controls for this test, exponent patterns, block counts |

For scope see the [barrier audit](barrier-audit.md).

## Post-push check

Re-fetched [f93567cd73b459b88c07cd846b9b3db73447a138](https://github.com/yo4e/PvsNP-Cartography/commit/f93567cd73b459b88c07cd846b9b3db73447a138)
after advancing main from 0bc8acc7f79db76d26e4a92cc4c5b50a457d0546.
The commit, head and tree 953c1ab3d707d662bd14d746922fa83c97937b71 matched.
All 29 changed files were fetched by commit and compared with the
staged data by returned blob ID, content, locally recomputed blob ID
and SHA-256. The pinned revision was materialized in a fresh directory.
There the command above exited 0, including cmp, with the four
digests in [the pinned transcript](https://github.com/yo4e/PvsNP-Cartography/blob/f93567cd73b459b88c07cd846b9b3db73447a138/expeditions/068-projections/replay.txt).
The updated body and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8223585558) of open Issue 40
were retrieved and matched. This entry records that earlier revision.
It does not retroactively certify the analysis.
