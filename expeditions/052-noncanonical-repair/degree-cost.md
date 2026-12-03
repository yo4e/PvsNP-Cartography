# Degree, error, and counting ledger

December 3, 2026 JST. Companion to [the explicit family](obstruction.md).
The purpose of this ledger is to price a necessary degree increase, not
assert a matching upper construction or a new counting algorithm.

## 1. A quantitative implication with the gap branch retained

Use the fixed compiler of Expedition 050, with all its public geometry,
physical aliases, gates and pins. Let C(k)>0 and put

    delta = 2^(-3r)/J,     d = r+b,     J=2^b,
    rho_A = 1-K_A/N > 0,
    E(k) = max(0, log2(2 C(k) kappa_A/(rho_A J))).

On the family, Delta_d=delta when d<3r. If a tuple of row degree D has
V(Pi)/N <= C(k) delta and C(k) delta<tau, then

    D >= 3r-E(k) = 3d-3b-E(k).                         (1)

For D>=3r this is immediate. For D<3r the all-proof rigidity lower
bound is min(tau,rho_A*2^(-D-1)/kappa_A). Since its tau branch exceeds
the proposed upper bound, the other branch must be at most C delta;
rearrangement gives (1). An integer D also obeys the ceiling of the
right-hand side. If C delta>=tau, this argument supplies no such degree
cost: never discard that condition.

C is a multiplicative loss on the RAW failure sum V/N. A formulation
using uniform actual-clause failure V/(MN) has loss M*C in this ledger.
M is polynomial for the fixed compiler, so this preserves the leading
asymptotic factor, but not the exact finite inequality.

The positive source profile is a minimum over every allowed p and every
satisfying w. The lower bound is a minimum over every shared raw/gate/pin
tuple, including noncanonical and non-codeword roots. Hence (1) is not
an obstruction to one named extension algorithm. Its scope is nevertheless
only the explicitly admitted structured-template family; realization as
the output of the particular BV14 machine reduction is unproved.

## 2. The counting-scale family and coefficient cost

For ANY fixed integer q>=3, choose

    m = q*r*ceil(log2(r+1)),
    L = 6*r*m+9*r-5,   b=ceil(log2 L),   k=m+b+s0.

Then J=O_q(r^2 log r), b=O_q(log r), and

    d = r+O_q(log r) = (1/q+o(1))*k/log2 k.

For fixed field rates, kappa_A and tau^(-1) are polynomial in k. If
C is polynomially bounded and positive, C delta<tau eventually and
E(k)=O(log k). Thus every such uniform lift must have

    D >= 3d-O(log k).

For each fixed epsilon>0 and fixed A, D<=(3-epsilon)d+A log k fails on
sufficiently large members. The constants may depend on the specified
compiler, C and q. No small finite fixture is asserted to have reached
this eventual gap regime: the universal agreement constant in kappa_A
has not been assigned an invented numerical value.

A dense degree-s Boolean polynomial on n variables has

    B(n,s) = sum_(i=0..min(s,n)) binom(n,i)

coefficient bits. At n=Theta(k) and s=Theta(k/log k),
log2 B(n,s)=O(k log log k/log k)=o(k). Polynomially many shared proof
rows still use 2^o(k) guessed coefficient bits. This does not mean that
enumerating all coefficient lists takes 2^o(k): that number is
2^(2^o(k)). In the hierarchy application these lists are nondeterministic
guesses, while building their explicit clause polynomials must be paid
separately. The named family itself has a polynomial-size public template.

For the original actual clause representation, substituting degree-D
rows into width-three constraints gives clause polynomials of degree
at most min(3D,k). Thus a hypothetical construction near the necessary
D=3d boundary comes with a generic substitution bound near 9d, before
any additional algebraic cancellation is proved. This is an upper bound
used in a counting ledger, not a lower bound on every actual clause degree.

The imported degree-s GF(2) counting algorithm has running time
2^(k-Omega(k/s)+O(log k)) for its stated coefficient input. The constants,
polynomial number of clauses, coefficient construction and unary hierarchy
clock must all be paid as in the predecessor records. Choosing q large
can make the source degree's fixed coefficient small, but this ledger
supplies no numerical safe q, no matching D=3d lift, and no complexity
consequence. The factor-three necessity is therefore a genuine cost
constraint on a proposed bridge, not a shortcut around its missing part.

## 3. Why a codeword-only repair is still too narrow

In the [derivative-chain family](constructive.md), all exact source
assignments have degree at least m, while a source approximation of degree
about sqrt(m) has superpolynomially small positive error. Suppose D<m and
a shared tuple with degree-D rows has V/N<tau. Its A root cannot already
be an RS_A codeword: in 050's arbitrary-proof rounding, the nearest A
codeword would then be that root itself. The decoded source would be
satisfying and have degree at most D, contradicting r_*>=m.

Thus any low-error lift in that degree range must use a supplied A root
OUTSIDE the code, even though soundness later rounds it to a codeword.
This does not prove that such a tuple exists, that it can be found
uniformly, or that its failure can meet C Delta. It sharpens the search
space: changing from one admissible codeword to another is insufficient
on this family. Allowing non-codeword words is already part of V_D.

## 4. An exact positive subcase has different hypotheses

For a satisfiable structured source closed under coordinatewise AND or
OR, [orbit closure](source-structure.md) gives a type-only satisfying
assignment of degree at most b. The complete 050 proof then has degree
Phi(b)=O(log k) and zero failure. Horn/dual-Horn and type-renamed versions
supply explicit examples. The averaging proof uses that closure; it does
not transfer to arbitrary 3CNF or affine solution sets. The cubic graph
in the main family is outside those closure shortcuts.
