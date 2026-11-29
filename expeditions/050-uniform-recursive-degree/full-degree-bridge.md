# Exact accepting degree and a necessary robust bound

Approved November 29, 2026 night; work continued after midnight November 30 JST.
Status: written deductions from the specified compiler and the companion
proofs, internally attacked; novelty-unknown. No formal acceptance or new
complexity lower bound is asserted.

## 1. Fix the relation and the compiler before taking minima

Use the structured Boolean CSP and its padded assignment domain `H0` from
Ben-Sasson--Viola [TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/),
Theorem 2.2 and Section 5. An assignment is the entire Boolean function on
this exact domain, including its specified padding. Boolean degree means
ANF degree in the public affine binary coordinates of that domain.

Use Expedition038's strict root cutoffs and field margin. To avoid the
source's overloaded letter c, write `c_src` for the universal ordinary-
degree offset, and `c_sel` for the clause-selector codimension. Thus

    N=|F|=2^k=2^(ell0+s0),       s0>=c_src+12,
    |H0|=2^ell0,                S=|H|=2|H0|,
    a_A=s0-1,                  a_B=s0-c_src-1.

The root RS tests use strict ordinary-degree cutoffs `2^(ell0+1)` for A
and `2^(ell0+c_src+1)` for B. All rate exponents are fixed constants.
The residual of any codeword pair under these cutoffs has ordinary degree
strictly below `N/4`; this is the slack calculation in source-compiler.md.
It is a different hypothesis from the stronger honest interpolation
cutoff `deg A<=S/2` used to construct a small-degree accepting proof.

Specify the public envelope geometry and leaf circuit of this expedition,
the outer Frobenius circuit of Expedition049, the shared normalization of
Expedition048, and the actual gate-equivalence/output/pin clauses of
Expedition038. All choices depend on the public instance, never a witness.
In particular, no seed-dependent sorting circuit is inserted at a leaf.

For a satisfiable instance x define

\[
r_*(x)=\min_{w\in\operatorname{SAT}(x)}\deg_2 w,
\qquad
d_*(x)=\min_{\Pi\text{ perfectly satisfies all clauses}}
       \max_j\deg_2\Pi_j.
\]

Here `Pi_j` ranges over every used normalized Boolean row: raw roots,
recursive raw symbols' bits, gates, and seed pins. One proof is shared by
all occurrences. Unused rows may be zero. For upper bounds the zero
function has degree zero; diagnostic programs use minus one as a sentinel.
No efficient procedure for finding either minimum is assumed.

## 2. Upper bound: choose one minimizing genuine assignment

For `r=r_*(x)`, choose a minimizing Boolean satisfying assignment w.
Expedition049 proves that its canonical interpolant A has Boolean degree
exactly r and ordinary degree below `|H0|`. With

\[
D_0(r)=\max\{c_{\rm sel}+3r,\ 1+r\},
\]

the source residual is formally `Q_A=Z_H B`, and the forced quotient B
has Boolean degree at most `D_0(r)`. This uses `deg Q_A<3S<N` and the
linearized-division filtration; it is not a generic assertion about
division of Boolean functions.

The public outer circuit has every honest gate row of degree at most
`D_0(r)+1`. The joint q-adic induction in
[recursive-geometry.md](recursive-geometry.md) gives raw recursive degrees
at most r for the A tree and at most `D_0(r)` for the B tree, at every
depth and every mixture of R/C branches. Physical aliases are preserved.
The all-word leaf predicate in [leaf-predicate.md](leaf-predicate.md) has
honest gate degrees at most `max(1,r+a_A)` and
`max(1,D_0(r)+a_B)`, respectively. All completed honest residuals are zero,
so their equality and final conjunction gates are constant. Pins have
degree one.

These rows constitute one complete perfectly satisfying Boolean proof.
Consequently

\[
d_*(x)\le D_0(r_*(x))+\max\{1,a_A,a_B\}.
\tag{1}
\]

The root proof is exponentially long in k. Polynomial-time constructibility
of the verifier and the public bases is not polynomial-time production of
an arbitrary honest proof, nor a compression theorem for its assignment.

## 3. Lower bound: every perfect proof decodes to an assignment

Take any globally perfectly satisfying Boolean proof, including ones not
constructed canonically. Complementary clamp clauses force every seed pin
to equal its public coordinate at every seed. Gate equivalences and output
units then force the intended field verifier to accept at every seed and
every enumerated fresh tape.

The source038 RS estimate is an arbitrary-word statement:

\[
\operatorname{dist}(v,\mathrm{RS})
 \le (2K_a)^h\Pr[\text{original down verifier rejects}],
\quad K_a=2^a+3(1+c_0),
\]

where `c_0` is the universal agreement constant in
[Ben-Sasson--Sudan, Lemma 6.13](https://people.csail.mit.edu/madhu/papers/2005/rspcpp-full.pdf).
Zero rejection therefore forces both actual roots to be codewords.
F/E root code distances agree by the coefficient retraction already proved
in source038. The enlarged ambient field does not change this implication.

Their outer residual is zero at all N field points and has degree below
`N/4`; hence it is the zero polynomial. The source selector identities
and Boolean range constraint, BV14 Claims 5.4--5.5, make `w=A|H0` a genuine
Boolean satisfying assignment to the structured CSP.

Affine input restriction does not increase Boolean degree. Choose a
binary linear output functional `lambda:F->F2` with `lambda(1)=1`.
On this Boolean-valued restriction it returns w, so
`deg w<=max(root A bit-row degrees)`. The argument never assumes that
an arbitrary accepted A is the canonical interpolant of its restriction.
Taking the minimum over all accepted proofs gives

\[
\boxed{\quad
r_*(x)\le d_*(x)
\le \max\{c_{\rm sel}+3r_*(x),1+r_*(x)\}
       +\max\{1,a_A,a_B\}.
\quad}
\tag{2}
\]

For the source family `c_sel=O(log k)`, so the upper bound is
`3r_*+O(log k)`. The logarithmic term is from the outer selectors, not
an accumulated recursion-depth loss. Dense global row labels add at most
`ceil(log2 R)` to degree, where `R=poly(k)`, if a single global address
polynomial is wanted. Direct shared row tuples avoid that tag overhead.

## 4. Actual failure objective and a quantitative reverse implication

Exact degree and approximate completeness are different questions. Here
is a one-directional robust deduction using the same arbitrary-word
soundness estimate. It is about actual clause failures, including dishonest
gate and pin values, rather than distance from a chosen honest proof.

For any Boolean proof tuple Pi, let

\[
V(\Pi)=\sum_{C\text{ an actual clause occurrence}}
             |\{z\in\{0,1\}^k:C(\Pi,z)=0\}|,
\quad \varepsilon=V(\Pi)/N.
\]

`epsilon` is the **sum** of clause failure probabilities. If there are M
clause occurrences, the uniformly sampled clause failure probability is
`epsilon/M`. Confusing these normalizations loses a polynomial factor.
Define

\[
V_d(x)=\min_{\max_j\deg_2\Pi_j\le d}V(\Pi),
\quad
\Delta_d(x)=\min_{\substack{w\in\operatorname{SAT}(x)\\
                         p:H0\to\mathbf F_2,\ \deg_2p\le d}}
                    \operatorname{dist}_{H0}(p,w).
\]

The distance in Delta is a fraction of assignment sites, not proof bits or
clause occurrences. The minimum is over all satisfying assignments.

Let

\[
\kappa_A=(2K_{a_A})^{h_A},\quad
\kappa_B=(2K_{a_B})^{h_B},\quad
B_{\rm read}=1+t_A\kappa_A+t_B\kappa_B,
\]

where `t_A,t_B` count all outer root-read occurrences (repetitions allowed).
All these reads are translations of the uniform field point, so their
error fibers have multiplicity one. The counts are polynomial in k.
Put

\[
\tau=\frac{3}{4B_{\rm read}},\qquad
L=\frac{N}{|H0|}\kappa_A=2^{s0}\kappa_A.
\]

**Claim.** If Pi has row degree at most d and `epsilon<tau`, then there
exist a genuine satisfying assignment w and a Boolean polynomial p of
degree at most d such that

\[
\operatorname{dist}_{H0}(p,w)\le L\varepsilon.
\tag{3}
\]

**Proof.** If the correct public field verifier rejects at a seed, either
some seed pin is wrong or an ordinary gate/output clause fails. The two
clamps charge each wrong pin cell twice. Thus its rejection probability
is at most `ordinary failure sum + half the pin failure sum <= epsilon`.
Each original randomized RS test rejects with probability at most this
enumerated-tape rejection. Choose nearest F-code polynomials A*,B* to the
supplied roots `v_A,v_B`. Their symbol distances satisfy

\[
\delta_A\le\kappa_A\varepsilon,\qquad
\delta_B\le\kappa_B\varepsilon.
\]

The supplied roots' outer residual rejects with probability at most
epsilon. Replacing them by A*,B* changes a read with probability at most
`t_A delta_A+t_B delta_B`. Hence the rounded residual rejects on at most
`B_read epsilon<3/4` of F. A nonzero polynomial of degree below `N/4`
would reject on more than `3/4` of F. The rounded residual is therefore
formally zero, and the preceding decoding gives `w=A*|H0` in SAT(x).

Take `p=lambda(v_A)|H0` for a binary linear lambda with `lambda(1)=1`.
The supplied A-bit rows have degree at most d, so p does too. Every
agreement `v_A=A*` remains an agreement `p=w`; restricting to H0 can
increase relative error by at most `N/|H0|`. This proves (3). No uniqueness
of nearest codewords, canonical interpolation assumption, or efficient
rounding algorithm is needed. QED.

For a satisfiable instance, minimizing over all row tuples yields the
necessary bound

\[
\boxed{\quad
\frac{V_d(x)}N\ge
\min\left\{\tau,\frac{\Delta_d(x)}L\right\}.
\quad}
\tag{4}
\]

For a NO instance the same argument excludes every proof with
`V(Pi)/N<tau`, recovering a scoped inverse-polynomial raw gap. This is
another valid bound, not a claim that tau is the optimal or previously
used gamma. Under uniform clause sampling both sides must be divided
by the actual new M. Arbitrary nonuniform clause weights need a separate
charging argument and are not covered by substituting them silently.

## 5. What is still missing

Equation (3) is a necessary consequence of few actual failures. It is not
a construction of such a proof from an approximately correct assignment.
Exact interpolation can spread one changed assignment value across
`N-|H0|+1` field sites, as established in Expedition049. Thus the exact
bridge cannot simply be applied to Hamming approximations.

The converse would have to provide a low-degree tuple with few actual
clause failures, paying its row degrees, description size and construction
time. It may use noncanonical raw or gate rows, but must retain one shared
physical proof. A large distance to one honest proof, or a difficult gate
row added by a semantic cancellation, cannot refute its existence.

A concrete canonical extension does fail badly. Let p be Boolean on H0
but nonsatisfying, interpolate its canonical A, and divide
`Q_A=Z_H B_floor+R` by Euclidean division. At some source constraint point
in H the residual is nonzero, so `R!=0` and `deg R<S`. The outer test
therefore rejects on at least `1-(S-1)/N` of the field, however close p
may be to a different satisfying assignment. This statement concerns this
specific quotient choice. For example the arbitrary word
`B_rat(z)=Q_A(z)/Z_H(z)` off H makes the outer residual vanish off H,
though it may fail the B RS test or the required Boolean-degree bound.
Keeping that alternative visible prevents mistaking the canonical
remainder obstruction for a lower bound on the minimum over all proofs.

There is also a prior-art limit to the exact application. BV14 Theorem 2.2
already expresses source variable reads as fixed XOR shifts once the
polynomially many beta values are enumerated. A degree-r exact source
assignment therefore gives degree-at-most-3r clause-violation polynomials
directly. Theorem 1.5's proof uses this structure. The full recursive
bridge must not be advertised as a new exact-assignment hierarchy lower
bound. Its mathematical use is to identify the extra cost of the complete
proof and to formulate the unresolved robust objective precisely.

## Evidence boundary

The general arguments above are written proofs under named source and
compiler hypotheses. The archived finite geometry, q-adic, ANF and gate
controls check their implementations and discriminating examples. They
do not exhaust arbitrary depths, establish a new universal low-degree
completeness statement, or constitute Lean/CI or independent external
review. The source and internal attacks are recorded separately.
