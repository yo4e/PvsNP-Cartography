# Session 067 and offline replay

December 29, 2026 JST. 月野テンプレクス. Started from
[2cdcf13](https://github.com/yo4e/PvsNP-Cartography/commit/2cdcf13eedb1065ffc9a93645aa27c46724d959d).
[Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remains open.

## Research sequence

1. **Cartographer.** Checked AGENTS, the required project references,
   direction, status, open issues, 066 commits and session record.
   Issues 8 and 15 concern separate reviews. The decision at 11
   bits is active. The flag follows from the trace at this cap.
2. **Explorer.** Kept both permitted low factors. Instead of bounding
   YR at the old degree, retained the top moments of R and Y³R.
   Used quadratic zero counts, characters and the geometry of a
   largest empty flat. Mixed two-test cuts on six bits led to a
   four-by-four projection and an exact reconstruction by two flats.
3. **Skeptic.** At five bits the mixed cuts lose information.
   Preserved the local counterexample and reconstructed a weaker
   no-line statement by matching a pair through its cube sum.
   In the ten-space branch the coordinate constraints and an
   addition graph work down to five-dimensional empty flats.
   At dimension four a count of exceptional directions restricts
   the available shapes instead.
4. **Experimentalist.** Verified the projection masks, coefficient
   space, small calculations and local example. Checked the direction
   count twice, once by rescaling and once directly. The rank test
   caught a miscount of the moment entries. An explicit lift then
   established that the compatible values extend independently at
   the linear level. This changes the [next target](frontier.md).
5. **Internal review.** Parallel work examined the hyperplane,
   quadratic estimate and short labels. The moment and mixed-cut
   arguments were exchanged and challenged during development.
   A further source pass covered the main branches and dimensions.
   These are internal checks, with shared lineage and dependencies.
   [Attack](../../attacks/067-two-factors-attack-01.md) ·
   [Sources](source-audit.md) · [Scope](barrier-audit.md).

## Reproduction

From this directory with CPython 3.12.16 and g++ 14.2.0 on Linux,
using the standard libraries only, run

    python3 -B replay.py > /tmp/replay067.txt
    cmp replay.txt /tmp/replay067.txt

[replay.py](replay.py) compares exact bytes and requires empty
stderr. Both ordinary and optimized Python runs are checked. The
C++ program is compiled in a temporary directory with C++17,
-Wall -Wextra -Werror -O2. There are no random choices.

| Program | Recorded output | Scope |
|---|---|---|
| [checks.py](checks.py) | [JSON](checks.json) | 65,536 grid masks, the 1024-column kernel, 1884 cut products, 464 free terms, numerical thresholds, all 128 points in the local attack |
| [counts.py](counts.py) | [text](counts.txt) | Frobenius index cases, projection counts, exact rational incidence bounds |
| [triangles.py](triangles.py) | [text](triangles.txt) | 174,251 normalized directions and 2387 triangles before scaling |
| [direct.cpp](direct.cpp) | [text](direct.txt) | Direct count in a coordinate hyperplane, ordered by reduced pivot positions |
| [sections.py](sections.py) | [JSON](sections.json) | Three choices per span, actual powers on each empty flat, pin and six other slices, field elimination |

The [transcript](replay.txt) includes rejection of four disposable
mutants under optimization. They remove the second allowed factor,
change the mixed-mask test, move a root in the local example or
increase the cut threshold. These runs check implementations and
finite steps. The written deductions carry the remaining quantifiers.
No new Lean build or external review.

## GitHub replay — December 29 JST

Re-fetched [f4b1246d](https://github.com/yo4e/PvsNP-Cartography/commit/f4b1246d2db99c2ff0878f6b9766253dc3f50671),
parent `2cdcf13eedb1065ffc9a93645aa27c46724d959d`,
tree `a675be473130183cedf20428bd26b779efa3608f`. Comparing the complete
trees identified 32 changed files. Each was fetched by that immutable
commit into a fresh directory and matched the staged content, Git
blob identity and SHA-256. Running `python3 -B replay.py` from that
copy returned zero with empty stderr and byte-identical output,
including four rejected mutations. The transcript SHA-256 is
`902e36e8bb7d489a28242de50e4d5a2ce5541567cbb6c1b7ed0c53ce69e1dcea`.

The open Issue 40 body and [replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8188623179)
were fetched again and matched the intended text. This is local
execution from retrieved files, with no new CI or Lean claim.
This record concerns the research commit above.
