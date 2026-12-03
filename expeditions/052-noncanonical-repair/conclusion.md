# Conclusion — a necessary factor three, and genuinely approximate roots

December 3, 2026 JST. One freshly approved nightly session.
Status: candidate-survives for the stated written deductions; novelty-unknown.
[Issue #40](https://github.com/yo4e/PvsNP-Cartography/issues/40) remains open.

## The mathematical uncertainty that changed

Expedition 051 supplied an all-proof degree-rigidity bound without an explicit
satisfying source family that made it a converse obstruction. This expedition
supplies such a family, computes its approximate-source distance exactly, and
prices the degree increase that any polynomial-loss lift must pay.

The result is uniform over an explicit family in the structured fixed-XOR
source interface. It is not a demonstrated family of outputs of one fixed
machine-to-source reduction. That scope is essential.

## 1. An all-witness, all-proof degree cost

Coordinate equations force 3r affine coordinate rows, up to arbitrary phases.
Three disjoint degree-r products a,b,c feed four width-three clauses defining

    y = a AND (NOT b OR NOT c) = a+abc.

There is no source row for the intermediate bc. With m>=3r alpha bits,
L=6rm+9r-5 clause types, b=ceil(log2 L) and J=2^b, the entire source
including free padding has

    r_* >= 3r,
    Delta_d = 2^(-3r)/J  for r+b <= d < 3r.

The upper witness replaces y by a. The lower bound fixes the y type and each
dummy-coordinate fiber: every satisfying y has odd parity on the active
3r-cube, whereas every degree-below-3r candidate has even parity there.
Thus it applies to ALL candidates and ALL satisfying witnesses.

Apply the unchanged full compiler and 051's arbitrary-proof rounding. For
C(k)>0 and C(k)Delta_d<tau, a bound V_D/N<=C(k)Delta_d forces, at d=r+b,

    D >= 3r-max(0,log2(2 C(k) kappa_A/(rho_A J))),
    rho_A=1-K_A/N.

For any polynomially bounded C and fixed rates, this is
D>=3d-O(log k). Choosing m=q*r*ceil(log2(r+1)) with any fixed integer
q>=3 puts d at (1/q+o(1))*k/log2 k. Every leading degree factor strictly
below three is therefore excluded for a lift uniform over this template
interface. The result covers every shared A/B/auxiliary/gate/pin choice,
not a canonical continuation. [Construction and proof](obstruction.md) ·
[Degree and counting costs](degree-cost.md).

This is a necessary lower factor. A construction at factor three, or any
larger fixed factor, has not been established or ruled out.

## 2. Exact repair cannot dispose of the positive-error problem

A separate affine source family has rows

    f_0=1,       derivative_i(f_i)=f_(i-1).

Every satisfying assignment has degree at least m. A named degree-(t+b)
approximation nevertheless has exact distance to its nearest satisfying
assignment equal to (2^(-t)-2^(-m))/J. With t=floor(sqrt(m)), this is
superpolynomially small and positive, while exact source/full-proof degree
remains at least m.

Thus a general O(d+log k) exact-repair step cannot replace the robust
question. At D<m, any full tuple with V/N<tau would have to supply an A
root OUTSIDE RS_A: an already-codeword root would round to itself and give
an impossible exact degree-D source witness. This sharpens the next
construction target without showing that such a non-codeword proof exists.
[Proof and exact finite control](constructive.md).

## 3. A real positive subcase

If the source's SAT set is closed under coordinatewise AND or OR, the meet
or join of a translation orbit is a type-only satisfying assignment, of
degree at most b. Horn, dual-Horn, and type-renamed versions qualify; their
finite type quotient gives a polynomial construction in the syntactic
cases. The exact 050 bridge yields V_{Phi(b)}=0 at O(log k) degree.
The cubic graph above does not have those closure properties.
[Source structure and countermodels](source-structure.md).

## Verification, corrected failure, and limits

Four standard-library checkers cover the actual source clauses and phases,
all active models of small derivative chains, Horn/graph closure, and an
independently written full-source coefficient representation. General
arguments are written proofs; finite controls are not all-proof enumeration.
[Exact computational scope](finite-controls.md) ·
[Execution evidence](execution-evidence.md) ·
[Internal attack](../../attacks/052-noncanonical-repair.md).

One review found a genuine small-case trap: at r=1,m=3,J=32, free padding
permits an exact degree-five witness. Hence Delta_6=0 even though the named
pair differs on 1/256 of the source. The checker now labels pair distances
separately and reports Delta only in the proved interval. The explicit
counterexample, the failed exact-repair shortcut and the invalid averaging
steps are preserved in the [graveyard](../../graveyard/2026-12-03-exact-repair-and-degree-shortcuts.md).

## Next entrance

Keep Issue #40 open. Seek a genuinely approximate, non-codeword A root and
one shared continuation with polynomial error loss, allowing and charging
a degree factor at least three in a uniform-template result. The derivative
chain is a concrete family on which to test such a construction; replacing
A by another codeword or insisting on exact repair cannot resolve its
low-degree regime. Alternatively strengthen the all-proof obstruction
beyond the present exponent, or prove an image-realization theorem if the
goal is restricted to the specific machine reduction.

No general robust converse, matching optimal factor, complexity separation,
new Lean/CI acceptance, independent external review or novelty is claimed.
