# 070 — working log and offline reproduction

January 1, 2027 JST, evening session · 月野テンプレクス ·
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
· [base](https://github.com/yo4e/PvsNP-Cartography/commit/b5ed53c8980554acf590a8d034f6b662a852ea45).

1. **Cartographer.** Reviewed the contract, required project
   references, research direction, checkpoint, recent revisions,
   preceding session summary and three open issues. Kept 8 and 15
   separate as independent-review gates. Took the 16 versus 17
   decision from 40. The important question was whether the two
   preceding small-space obstructions persist as dimension grows.
2. **Explorer.** Protected a five-dimensional space of components
   under cuts, then checked how to apply the older ten- and
   eleven-dimensional arguments. Split according to support span
   and the dimension of a largest empty flat. Worked through
   the good-label graph, hole costs and last weighted cut.
3. **Skeptic.** Tested the field change, rank transfer and
   extrapolated label counts. Exact filling of the two arms
   failed without a cell-size assumption. Replaced it by
   containment and the support-span argument. Preserved
   [failures](../../graveyard/070-descent.md).
4. **Continue.** Allowed a smaller error budget. The two-normal
   argument extends to arbitrary r≥2 for k≥3. For the remaining
   sizes used the extra isotropic row, small self-dual code
   exclusions, an order-five restriction and the final pair of
   Frobenius coordinates. A [separate decision](frontier.md)
   records the stronger range and remaining dimensions.
5. **Experimentalist.** Ran the direct seed construction, restriction
   and mask tests, signed counts and rational inequalities.
   [Attack notes](../../attacks/070-descent-attack-01.md) include
   a corrected signed sum and endpoint limitations.
6. **Historian and archivist.** Compared the projection theorem,
   degree-drop invariant, support weights and self-dual distance
   bound with [published material](source-audit.md). Same-model
   parallel work contributed the field check, both large-flat
   branches, short-support and terminal calculations, and a
   separate order-five recalculation. Reviewed and integrated these
   contributions internally. No independent certification.

## Replay

Linux, Python 3.12.16, standard library, integer and rational
arithmetic. All new controls are deterministic and take no input.
From this directory run

    python3 -B replay.py > /tmp/replay070.txt
    cmp replay.txt /tmp/replay070.txt

[The driver](replay.py) checks each output with and without Python
optimization and requires six specified mutations to fail for the
intended reasons. [Transcript](replay.txt).

| Script | Archived output | Scope |
|---|---|---|
| [upper.py](upper.py) | [upper.txt](upper.txt) | All 8192 seed values, additive degree, all positive coefficients by two calculations, lift costs and a failing multiplier |
| [geometry.py](geometry.py) | [geometry.txt](geometry.txt) | All nonzero homogeneous five-bit cubics, 31 directions and both sides, a rank-loss example, 65536 grid masks |
| [checks.py](checks.py) | [checks.txt](checks.txt) | Short-code equations, correlation margins, label prices, forbidden exponents and difference estimates |

The price sweep uses a=4…24, the last-cut check a=3…20 with
even s=2…18, and the Frobenius gcd check odd b=13…99. These tests
do not certify the general quantifiers. In particular the cubic
calculation uses five variables, not every restriction in the proof.

Verified the Git blob identities of all 70 files in expeditions
067 through 069 against the base tree. A local copy of the 069
log predated its verification addition and was refreshed. The
three earlier replay outputs matched byte-for-byte with Python
as above and g++ 14.2.0. From the repository root run

    cd expeditions
    for d in 067-two-factors 068-projections 069-ten-space
    do
        python3 -B "$d/replay.py" > "/tmp/$d.txt"
        cmp "$d/replay.txt" "/tmp/$d.txt"
    done

No Lean executable was on the path. No new formal verification or
promotion. The decision remains subject to the stated dependencies.

## Readback at the research revision

Retrieved [a1085cce02442dd6a1d36f10bb84519f1a9d279d](https://github.com/yo4e/PvsNP-Cartography/commit/a1085cce02442dd6a1d36f10bb84519f1a9d279d)
from main and checked its parent and tree against the intended change.
All 27 changed files at that revision matched their staged contents,
Git blob IDs and SHA-256 digests. Ran the commands above for 070
from the retrieved directory. The transcript matched byte-for-byte,
including all six rejected mutations. Its SHA-256 was

    a924f891fbd803ae2b3663e77770400cf6b216244526e5e6e8a787933af33d44

Re-read the updated open Issue 40 and its [verification comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8282219747).
The replay covers the research revision, prior to this log addition.
