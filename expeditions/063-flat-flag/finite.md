# Finite evidence and replay

Use stock Python 3.12, g++ with C++20 and the files in this directory.
Run `python3 -B replay.py`. [The runner](replay.py) checks exit status,
empty stderr and exact stdout against the stored outputs. It compiles
the C++ control in a temporary directory with all listed warnings fatal
and runs each Python check both normally and with optimization.
All counts are deterministic. The larger-base search uses the recorded
pseudorandom seed. No network, external packages or Lean needed.

## Four tables, two verification methods

In [seeds.json](seeds.json) the first 16 entries of each point list
give the flag, and corresponding values give R. All omitted values
are zero. Encode a field element by the coefficients of its polynomial
modulo X⁷+X+1 with constant bit first. The pin is included in both
supports. The joint count on nonzero inputs subtracts the pin first.

| Record | R size | Union | Inverse misses | Flag misses | Joint misses |
|---|---:|---:|---:|---:|---:|
| first | 31 | 32 | 3,870 | 1,935 | 3,999 |
| narrow | 29 | 31 | 3,612 | 1,935 | 3,870 |
| smaller | 28 | 31 | 3,483 | 1,935 | 3,870 |
| split | 31 | 32 | 3,870 | 1,935 | 3,999 |

[ambient.py](ambient.py) builds the quadratic extension with
u²=u+1. A root in E would have multiplicative order three, which
cannot divide 127. It checks every nonzero inverse by multiplication
and all norm fiber sizes. It computes on all 16,384 inputs with the
actual norm and quotient. The binary subset transform gives seed
degree four, ambient inverse degree seven and ambient flag degree six
in all four cases. The top binary coefficient span has dimension
seven. For the third record the disjoint error counts are 1,935
inverse-only, 387 flag-only and 1,548 shared. The [raw output](ambient.json)
also lists all 128 free shifts by cYQ. One can ensure that supp R
contains the flag without changing the union. The unshifted smaller
record illustrates the risk of counting inverse errors alone.

[audit.py](audit.py) separately checks the power sums by polynomial
long division. It enumerates forbidden rows directly from the cost,
compares them to the explicit moment list and finds a nonzero
coefficient attaining the target cost. For smaller it is 13 at
exponent 15. It verifies each flag space and checks every possible
nontrivial period by testing shifts of zero. A one-entry perturbation
breaks the zero moment. A two-entry perturbation preserves that
moment but breaks the next one. [Exact output](audit.json).

The [block search](discovery.md) regenerates first and smaller, and
includes another intermediate witness with inverse size 30. The
narrow table came from an exploratory variation of the erasure
order and is supplied directly as an additional test. The certificate
validation does not depend on reproducing the search order.

## Matching three slices

[split.py](split.py) replays a second route to the 5+5+6 distribution
in [flags.md](flags.md). The input bases are the nine bases visited
in the exploratory C++ run. That run used mt19937 seeded with 111,
taking twice each draw modulo 64 (reduce the draw before doubling)
and skipping dependent vectors. The replay freezes the bases directly.
They span the even-coordinate hyperplane, with the first four vectors
giving the flag space and the first three giving a subspace of it.

Within each of the first two outside bins choose five of the eight
positions in the first half. In the last bin choose three positions
per half. On each chosen set impose zero sums of R and YR. Solving
for the first two values gives the columns in frames. Match the
remaining nine coordinates, the two first moments in each of four
directions and the Y⁷ moment. For each common basis vector in the
first two spans, project the two three-point contributions modulo it
and look for equal projective images. These are filters. A full
49-row solve, pin one and last flag entry zero, decides acceptance.
The run examined 26,023 five-set pairs and tried ten full solves
through its first success. It is intentionally incomplete. For
example, it need not try all combinations in a larger intersection.
[Output and basis](split.json).

## Additional base dimensions

[The other search](families.py) fixes W={0,1,2,3} in polynomial
coordinates. Write u=p+q and choose the nine indices

    0,p,q,u, s₀, i,i+p, k,k+q,    k=i+s₀.

Here s₀ names a point, not the error exponent. For distinct indices
and binary-independent p,q,s₀,i, the block plane is {0,p,q,u}.
The preimage of their four-dimensional span is H. The distinctness
test suffices, because a space of dimension three cannot contain
nine points. Expanding e₃ gives the equation

    u(i²+s₀ i) = u³ + (u²+pq)s₀ + u s₀² + s₀³.

Let d be the right side divided by u. In odd dimension try
i=s₀ Σ_{j even, 0≤j<b} (d/s₀²)^(2^j). Squaring the sum and
adding it back gives the argument plus its absolute trace.
Recompute e₃ to reject the trace-one case. The three erasures
at s₀,i,i+p and one at k suffice. The program constructs B on
the four flag blocks by the remaining affine checks and sets B(u)=0.
It uses random.Random(63000+b) and at most 200,000 draws of the
triple, stopping at the first verified hit per b.

| b | Draws | Admissible sets | Erasure pairs tested | Forbidden moments | Joint degree |
|---:|---:|---:|---:|---:|---:|
| 9 | 30 | 5 | 72 | 81 | 11 |
| 11 | 39 | 4 | 62 | 121 | 15 |
| 13 | 570 | 72 | 1,149 | 169 | 19 |
| 15 | 2,147 | 276 | 4,404 | 225 | 23 |

[Tables and moduli](families.json) use log-table multiplication
following a generator check. The independent sparse check reads
the tables and uses polynomial arithmetic instead. Each union has
32 points including zero. The exact ambient degrees for these four
cases follow from the spectrum, without an ambient truth-table run.
No hit-rate or all-dimensions inference uses the search prefixes.

## Obstruction checks

* [flag28.cpp](flag28.cpp) checks 13,888 six-bit representatives
  and the ambient-coordinate degree tests. Every weight-28 quadratic
  in a six-space is covered up to scaling the space to trace zero
  and translating the quadratic to the chosen lighter sign for its
  polar form. Only the paired degree conditions are transported.
  The rank on the flag is 26. On its complement the six remaining
  row coordinates include 1,Y. Projecting modulo the first pair
  detects all dependent triples and quadruples by zero and equal
  projective images. The [counts](flag28.txt) include 818,072,640
  four-sets covered by this grouping. The symbolic [separation
  proof](flag28.md) uses different checks.
* [flag32.py](flag32.py) evaluates the single representative of
  [flag32.md](flag32.md). It finds 296 planes, one component of
  127 directions and restricted quadratic rank 24. [Output](flag32.json).
* [Single-orbit tests](third-rank.md) and [paired-orbit tests](pair-rank.md)
  bound the rank or number of rotation orbits needed by any
  seven-bit solution. Those extra exclusions do not enter the
  argument for exact degree seven.
