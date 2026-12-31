# 069 — overnight session and exact replay

January 1, 2027 JST following the December 31 request.
月野テンプレクス · [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40)
· [starting revision](https://github.com/yo4e/PvsNP-Cartography/commit/b4fa654ce39d08d992eb09b4ceb78271b42c0b3c).

## Research sequence

1. **Cartographer.** Checked the operating contract and project
   references, the open issues, the two latest commits and the
   068 log. The independent reviews 8 and 15 remain separate.
   Focused on the remaining ten-dimensional case in 40.
2. **Explorer.** First obtained a nine-flat lower bound of 225 by
   projecting again and using 067's nine-direction rank argument.
   The endpoint count on six- and eight-flats gave a shorter path
   to 222, enough to settle the two lowest cases. The written proof
   uses only the second path.
3. **Skeptic.** Balanced quadratics defeated an indiscriminate
   weight-to-rank test. Kept character estimates on the affected
   cuts and applied the four-piece rank test where valid. The
   remaining single-half case required recovering an amplitude
   on the other half. Comparing functionals on pairs of supported
   points avoided an unproved consistency assumption.
4. **Experimentalist.** Checked the exact thresholds, combinatorial
   partitions, binary graph and collinearity spaces, negative
   examples and independent upper construction. Rechecked the
   older transcripts listed below. The new finite work does not
   exhaust pinned residuals at cost twelve.
5. **Historian and reviewer.** Reviewed the [strict spectrum source](source-audit.md)
   and [attacked](../../attacks/069-ten-space-attack-01.md) the
   application at the two endpoints. Same-model parallel work
   contributed the six-flat endpoint, quarter partitions, balanced
   graph analysis, pair reconstruction and contextual critique.
   All were checked and integrated internally. This has no
   independent-review status.
6. **Continue.** The [rank extension](extension.md) tests which
   parts can carry to larger fields. A shortcut failed at fifteen
   bits. Restricted shifts repair the count. The next case and
   limitations are in the [decision](conclusion.md).

## Reproduce from this directory

On Linux, CPython 3.12.16, standard library, deterministic, run

    python3 -B replay.py > /tmp/replay069.txt
    cmp replay.txt /tmp/replay069.txt

[replay.py](replay.py) runs ordinary and optimized Python, requires
empty stderr and exact output bytes, then runs four negative mutations
in a temporary directory. [Digests and mutation outcomes](replay.txt).

| Calculation | Exact output | Scope |
|---|---|---|
| [checks.py](checks.py) | [text](checks.txt) | character floors, cut prices, rank tests, exception counts |
| [geometry.py](geometry.py) | [text](geometry.txt) | [rank and failure controls](geometry.md) |
| [upper.py](upper.py) | [text](upper.txt) | field cycle and direct trace-product expansion |
| [shifts.py](shifts.py) | [text](shifts.txt) | all small adjacent masks b=13…16 and exact margins |

For the earlier controls, checked 51 local files from the three
expeditions against their Git blob identities in the base tree,
including the two 066 files and all source and result files used
from 067 and 068. With g++ 14.2.0 and Python as above, from the
repository root, these commands each gave identical bytes:

    cd expeditions
    python3 -B 066-maximal-flats/eleven.py > /tmp/upper066.json
    cmp 066-maximal-flats/eleven.json /tmp/upper066.json
    python3 -B 067-two-factors/replay.py > /tmp/replay067.txt
    cmp 067-two-factors/replay.txt /tmp/replay067.txt
    python3 -B 068-projections/replay.py > /tmp/replay068.txt
    cmp 068-projections/replay.txt /tmp/replay068.txt

No new formal proof was run. Lean was absent from the executable
path. No status promotion or independent external review.

## Post-push check on the research revision

Re-fetched [79d8b8985cb9c051082ce573dafc7e92522fa79a](https://github.com/yo4e/PvsNP-Cartography/commit/79d8b8985cb9c051082ce573dafc7e92522fa79a)
after advancing main from b4fa654ce39d08d992eb09b4ceb78271b42c0b3c.
The commit, head and tree d5423486126d29eccecfbf85aa7c00a1e78624ad matched.
All 28 changed files were fetched at this revision and matched
the staged bytes, returned Git IDs, locally recomputed Git IDs and
SHA-256 digests. Running the above replay from the fresh copy and
comparing the [pinned transcript](https://github.com/yo4e/PvsNP-Cartography/blob/79d8b8985cb9c051082ce573dafc7e92522fa79a/expeditions/069-ten-space/replay.txt)
gave exit code 0, including four rejected mutations. The open
Issue 40 body and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8261159991) were read back and matched.
This entry refers to that earlier revision and its finite controls.
