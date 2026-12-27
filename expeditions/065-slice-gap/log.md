# Local research record — December 27, 2026 JST

One approved nightly session, starting at
[2e66c9f](https://github.com/yo4e/PvsNP-Cartography/commit/2e66c9f5b34a8edd582fbe1b7bf9baa353eb6417).
Checked the operating contract, README, protocol, barriers, prior
art, bibliography, direction, status, recent commits and 064 notes.
The active question is [#40](https://github.com/yo4e/PvsNP-Cartography/issues/40).
The separate review and formal gates in #15 and #8 remain in place.

## Iterations

1. **Explorer and experimentalist.** Tried to concentrate zeros
   in the 51-term space. [Orbit enumeration](orbit.md) found a
   restricted optimum of 80 zeros. Scalar-invariant supports in
   the whole field ran into the [line-sum bound](lines.md).
   Both attempts leave arbitrary partial orbits untouched.
2. **Explorer and skeptic.** Followed affine zero sets instead.
   Five-flat elimination gave a usable change of decomposition.
   Counting good labels around a four-flat left a seven-zero
   pattern that really occurs. The obstruction is to having the
   required patterns together. Rank and sign counts completed the
   [eight-space route](seven.md).
3. **Cartographer and explorer.** Abstracted the two-output
   [slice gap](gap.md). Matched it to the forbidden moments from
   063. The resulting removals handle the flat flag without
   assuming an inverse span, and quadratic restrictions handle
   small spans. Used the [strict shapes](source-audit.md) on
   Boolean flags and on derivatives.
4. **Skeptic.** Constructed an aperiodic endpoint. Switched to
   exposing a minimum slice and counting the union after a flag
   change. Rechecked small corners, then applied the slice analysis
   twice more to the [full-span question](frontier.md). The
   surviving interval is 106 to 128 inclusive at b=9.
5. **Historian and verifier.** Checked the exact strict range,
   compared the seven-bit endpoint with a covering-radius result,
   inspected the local arguments and reran the finite controls.
   Parallel internal work separated the orbit search, quadratic
   flags and the eight-space argument. Additional passes challenged
   the endpoint reduction and the four-flat incidence proof.
   These checks belong to this session, with no external acceptance.

## Reproduction

From this directory on Linux with Python 3.12.16 (standard library)
and g++ 14.2.0 in C++20 mode, run

    python3 -B replay.py > /tmp/slice-gap.log
    cmp replay.txt /tmp/slice-gap.log

[Replay script](replay.py) · [expected stdout](replay.txt).
All searches in replay are deterministic. No network, external data
or random seed is needed. Each Python check runs with and without
optimization, requires a zero exit and empty stderr, and compares
stdout as bytes. The temporary C++ build uses -O3 -Wall -Wextra
-Werror. Two deliberately altered files must be rejected.

| Inputs and method | Exact output | Scope |
|---|---|---|
| [cuts.py](cuts.py) | [cuts.json](cuts.json) | Strict masks, aperiodic flag, 46 folded indices and small half counts |
| [flag_checks.py](flag_checks.py) | [flag_checks.json](flag_checks.json) | [Finite quadratic and cubic controls](flags.md#finite-controls) |
| [flat_checks.py](flat_checks.py) | [flat_checks.json](flat_checks.json) | [Labels, crossings and small Walsh spectra](flat-checks.md) |
| [lines.py](lines.py) | [lines.txt](lines.txt) | Eight triangular pivot lists on 73 lines |
| [orbit.cpp](orbit.cpp) | [orbit.txt](orbit.txt) | Restricted six-orbit census and attaining coefficients |
| [orbit_check.py](orbit_check.py) | [orbit_check.json](orbit_check.json) | Direct evaluation and moments of the attaining word |

The two field encodings used by the local crossing controls and the
orbit search are separate. No raw coefficients are moved between
them. These records validate finite cases and arithmetic. They do
not mechanically check the written implications or all parameters.
[Conclusion](conclusion.md) · [attack](../../attacks/065-slice-gap-attack-01.md).

## Read-back at the research commit

[d1ecccf](https://github.com/yo4e/PvsNP-Cartography/commit/d1ecccf70f9967433dbb17564b80713e35e8fead)
has parent 2e66c9f5b34a8edd582fbe1b7bf9baa353eb6417 and tree
2dc682589c26bd14fbaf77a7c9108afc0b6091e5. Checked the recursive
difference against the parent, then fetched the commit and all
40 changed files by commit ID. Contents, Git blob IDs and
SHA-256 matched the staged files. Ran python3 -B replay.py on the
retrieved copy with exit zero and empty stderr. The output matched
[replay.txt](https://github.com/yo4e/PvsNP-Cartography/blob/d1ecccf70f9967433dbb17564b80713e35e8fead/expeditions/065-slice-gap/replay.txt)
byte for byte, SHA-256
b89b8b2737e1fd7f52cded992d633d3934f5a21c378949b6d9b4abf6cc5bb24c.

Updated the frontier of [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40),
retaining the prior entries. Read back the full body and the
[replay comment](https://github.com/yo4e/PvsNP-Cartography/issues/40#issuecomment-8121927597).
Issue 40 remained open. This addendum and the session link are
recorded separately from the replayed commit.
