# Session notebook — Expedition 066

December 28, 2026 JST, continued past midnight into December 29.
Lead 月野テンプレクス. One session on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
from [dd89d7d](https://github.com/yo4e/PvsNP-Cartography/commit/dd89d7d79fbf950e2de096d330193eb0325e25c5).

## Research sequence

1. **Cartographer.** Reviewed the operating contract, current
   issues, mandatory project references, research direction,
   status, recent changes and the 065 frontier. The unresolved
   inverse at a=3, s=2, b=9 takes priority here. The blind
   review and formalization gates in Issues 15 and 8 remain
   separate.
2. **Explorer.** Examined section counts at weight 128. The
   decisive constraint was the direction of each small slice.
   Contraction of its highest moment recovers the direction.
   At a largest empty flat a whole line of small labels is
   impossible for r≥2. Refined the old gap at k=3 and above,
   then used the weighted moments to clear punctures. This
   resolves the nine-dimensional branch including the counts
   130 and 133 against 128.
3. **Skeptic.** The count for two leftover slices scales
   incorrectly. Kept the failure in the [graveyard](../../graveyard/066-maximal-flats.md).
   Separated the r=1 cubic case, with a coefficient argument
   for large empty flats and a graph argument for small ones.
   Checked the d=4 and d=5 edge cases and separated the inputs
   of the gap induction.
4. **Explorer.** The lower argument survives increasing m
   with L fixed. Revisited the alternating construction of
   062. Restricting the sign count from geometric roots to
   the actual field required a Frobenius argument. With this
   correction the bounds match through m=2a+2 and one parity
   of m=2a+3.
5. **Experimentalist and skeptic.** Compared the explicit
   examples with canonical moments and a separate binary
   transform. Transferred the seed to a+1 to identify the
   mandatory even exponent in the remaining case. Built a
   separate eleven-bit control. The internal parallel checks
   covered the local moment comparison, the cubic inequalities,
   the root-space construction and the finite examples. These
   were integrated and checked as internal work. See the
   [attack record](../../attacks/066-maximal-flats-attack-01.md).
6. **Historian and archivist.** Compared with [support bounds](source-audit.md),
   recorded the [limits](barrier-audit.md) and the [new question](frontier.md).
   Status candidate-survives, novelty-unknown. No Lean check or
   external review.

## Offline reproduction

Use CPython 3.12.16, standard library only, integer arithmetic,
no random seeds. In this directory run

    python3 -B replay.py > /tmp/replay066.txt
    cmp replay.txt /tmp/replay066.txt

[replay.py](replay.py) checks normal and optimized runs against
the exact JSON bytes with empty stderr. Its [expected report](replay.txt)
includes four negative controls run with optimization on disposable
copies. The altered mask is a different valid cut that fails the
specific 496-point check. The other changes erase a moment, replace
the needed residue class or remove the pin.

| Program | Exact output | What is tested |
|---|---|---|
| [deep_checks.py](deep_checks.py) | [JSON](deep_checks.json) | Contracted moments for k=2,…,6, 32,768 label subsets at j=4, integer propagation |
| [edge_checks.py](edge_checks.py) | [JSON](edge_checks.json) | 680 parameter choices, 245,700 cut terms including 680 folds, 46,680 high pairs, plus gap and transfer checks |
| [next.py](next.py) | [JSON](next.json) | Ten matching upper witnesses for m=2a+2, a=3,4 and s=1,…,5 |
| [eleven.py](eleven.py) | [JSON](eleven.json) | One degree-13 example at a=3, s=2, m=9 checked at every seed |

The moment grid uses 3≤a≤10, 2a+1≤m≤2a+9, 1≤s≤10,
excluding m=2a+1 with odd s. The small-span loop visits
2,097 triples at 3≤a≤12, max(8,2a+1)≤m≤2a+12, 4≤d<m.
Its detailed d=4 graph loop is limited to M≤256. The transfer
loop enumerates the positive exponents for a=3,4,5 and s=2,4.
The [construction checks](next-checks.md) document field choices.
No computation here enumerates the allowable residuals or proves
a general lower bound.

## GitHub replay — December 29 JST

Re-fetched [7fbf381](https://github.com/yo4e/PvsNP-Cartography/commit/7fbf3816bed412de9ad60a7dd6418a6b2214f05b),
parent `dd89d7d79fbf950e2de096d330193eb0325e25c5`,
tree `30be3aa07e5122fc364d2a0d213e15b509acac5b`.
The tree comparison identified exactly 30 changed paths. A fresh
copy of those files matched the checked input by content, blob ID
and SHA-256. Running `python3 -B replay.py` there produced empty
stderr and matched the recorded transcript byte for byte, including
four rejected mutations. Transcript SHA-256
`38ee75a0eccb5197cd765efc119a6243dd30814273bc0ad3bdbb95a8fc8d4eee`.

The updated Issue 40 body and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8154960396)
were read back and matched the intended text. The issue remains
open. This entry records the research commit above and makes no
claim about its own commit.
