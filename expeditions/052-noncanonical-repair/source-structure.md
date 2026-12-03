# Source symmetries: an exact closed subcase and its limits

December 3, 2026 JST. Base `2d1f0a1414c6d2d50529c7b5be9a360f17ac4fd1`.
Role: source auditor and constructive critic, same model family as the lead.
The statements below are written deductions, not new kernel verification,
external review, or a novelty claim.

## 1. The actual source action

Write `H0 = H1 direct-sum H2`, with binary dimensions `m,b` and
`J=2^b`. A source assignment is one Boolean function `w(alpha,beta)` on
the entire domain, including the variable types unused by the clauses.
For each clause type beta its three addresses and signs have the form

    q_i(alpha,beta) = (alpha,beta) XOR S_i(beta),
    failure_beta(w,alpha) = product_i (w(q_i(alpha,beta))+b_i(beta)).

These are the fixed-XOR reads of Ben-Sasson--Viola, Theorem 2.2, and
Section 5.2, equations (2)--(4). The theorem says that a particular
machine reduction produces instances of this format. It does not say
that every table of such offsets is an image of that reduction.

For `h in H1`, define `(T_h w)(alpha,beta)=w(alpha+h,beta)`. Direct
substitution gives

    failure_beta(T_h w,alpha) = failure_beta(w,alpha+h).

Hence the full satisfying-assignment set `SAT(x)` is closed under every
`T_h`. This is simultaneous translation of every variable row. It does
not authorize translating three literal rows independently, changing
beta types, or deleting padding from the distance denominator.

## 2. Semilattice closure gives an exact degree-b witness

**Proposition.** Suppose `SAT(x)` is nonempty and closed under
coordinatewise AND. Then it contains a satisfying assignment independent
of alpha, of total Boolean degree at most b. The same conclusion holds
with coordinatewise OR in place of AND.

**Proof.** Choose any `w in SAT(x)` and form the finite orbit meet

    w_meet = AND_(h in H1) T_h w.

Every factor is satisfying by Section 1, and repeated binary closure
makes their meet satisfying. For any `g in H1`, translation permutes
the factors because `h -> h+g` is a bijection; thus `T_g w_meet=w_meet`.
The action is transitive on each beta row, so `w_meet(alpha,beta)=u(beta)`.
Every Boolean function on b bits has multilinear degree at most b.
Replace AND by OR for the other statement. This also covers `m=0`
and `b=0`. QED.

In particular the hypothesis holds for a Horn source formula, and the OR
version holds for a dual-Horn source formula. Here a Horn clause has at
most one positive literal after removing repetitions and tautologies.
The direct closure proof is short: if the meet of two satisfying
assignments made every antecedent of a Horn implication true, each of
the two assignments would make those antecedents true, so both would
make its positive consequent true. A clause with no positive consequent
cannot fail in the meet for the same reason. Complementing all variables
proves the dual statement. The polarity convention in the displayed
failure product makes `b_i=1` a positive literal.

The conclusion also applies when complementing variable types by a mask
`eta(beta)` turns the formula into a Horn or dual-Horn formula. Such a
mask commutes with the H1 action. Both the renamed invariant solution and
its inverse renaming still depend only on beta. An arbitrary alpha-
dependent renaming is not covered by this argument.

### A finite quotient avoids an exponential orbit computation

Write `s_i(beta)` for the H2 component of `S_i(beta)`. Build a formula on
the J variables `u(beta)` by replacing every literal read by
`u(beta+s_i(beta))`. There is one clause per beta. Any satisfying quotient
assignment lifts to a source assignment by ignoring alpha. Under the
closure hypothesis, the converse follows from the orbit proof. Thus
source satisfiability and quotient satisfiability are equivalent in this
closed subcase.

For a syntactically Horn quotient, an explicit polynomial procedure starts
all variables at zero and repeatedly sets the consequent of an enabled
implication to one. Reject if an enabled clause has no positive consequent.
There are at most J changes and J clauses of width at most three, so
repeated full scans take O(J^2) clause operations. Every forced bit is
required by every model; when no rule applies, all clauses hold. Querying
the public offset/sign circuits at all J beta values costs an additional
`J poly(k)`. This procedure needs neither an already known source witness
nor an approximation p. It does not decide unrestricted structured 3SAT.

### Consequence for the fixed complete compiler

Use precisely the public compiler and field hypotheses from Expedition
050, and let

    Phi(r) = max(c_sel+3r,1+r)+max(1,a_A,a_B).

For a satisfiable source in the stated closed subcase,

    r_*(x) <= b,       V_{Phi(b)}(x)=0.

The second assertion uses 050's exact full-proof construction, including
all shared raw rows, gates and pins. Since `b=O(log k)` and the rate
parameters are fixed, this is an exact `O(log k)`-degree positive subcase
of the repair question. It holds independently of Delta_d. No closeness
between the quotient solution and a supplied p is promised.

## 3. Translation invariance alone does not supply an average

Let a single variable row f satisfy

    f(alpha+e_1) = 1+f(alpha)

for every alpha. Encode this with the two clauses
`f(alpha) OR f(alpha+e_1)` and
`NOT f(alpha) OR NOT f(alpha+e_1)`, each padded to width three if needed.
Separate beta types carry the two clauses. The instance is satisfiable,
for example by `f(alpha)=alpha_1`, and its solution set is both affine
and majority-closed. It has no solution invariant under e_1.

Consequently translation invariance and majority closure do not imply
an invariant satisfying witness or justify this orbit-averaging proof.
Here b=1 and the displayed solution has degree one, so this example does
not refute a degree-b bound by a different argument. The companion affine
chain supplies the separate large-degree obstruction. For the two-point
row the orbit is `01,10`:
its meet is `00`, its join is `11`, and both violate a clause. A real
orbit average is fractional. Coordinatewise tie breaking produces one
of those two invalid constant rows. A ternary-majority polymorphism does
not permit an even-arity symmetric orbit majority with a tie rule.

Affine solution sets are closed under sums of an odd number of models,
not arbitrary sums. An H1 orbit has even size when m>0. For instance,
the forced constant row `f_0=1` in the companion derivative-chain
construction becomes zero after XORing all `2^m` translates. Division
by that orbit size is unavailable over GF(2). Odd orbit combinations
remain possible but provide no automatic degree reduction; the chain
forces large exact degree for every solution.

## 4. Independent attack on the three-product graph

The main expedition uses three products on disjoint r-coordinate blocks,
denoted a,b,c, and a distinguished row y. Its four graph clauses are

    (NOT y OR a),
    (NOT y OR NOT b OR NOT c),
    (NOT a OR b OR y),
    (NOT a OR c OR y).

All sixteen assignments to `(a,b,c,y)` were checked directly. Their
conjunction is exactly

    y = a AND (NOT b OR NOT c) = a + abc

in the Boolean function ring. Replacing y by a makes only the second
clause fail, precisely when `a=b=c=1`; the other three always pass.
Keeping this four-clause graph directly is important: introducing a
separate `bc` variable would add a degree-2r source row and change the
named low-degree approximant.

This graph has none of the four closure shortcuts above. The following
are explicit witnesses, with coordinate order `(a,b,c,y)`:

| Operation | Satisfying inputs | Nonsatisfying output |
| --- | --- | --- |
| AND | `1001`, `1110` | `1000` |
| OR | `0010`, `1101` | `1111` |
| Majority | `0000`, `1001`, `1110` | `1000` |
| Ternary XOR | `0000`, `0010`, `1101` | `1111` |

The graph check is a finite truth-table fact, not an all-proof verifier
enumeration. Its asymptotic use needs the separate coordinate forcing,
product gates, type accounting and full-proof rigidity argument.
The executable [check_source_closure.py](check_source_closure.py) and
[exact output](source-closure-results.json) preserve this check, all 196
ordered satisfying-input pairs for the four three-variable Horn sign
patterns and their duals, and the two-point averaging counterexample.
The ordinary and optimized Python executions both succeeded and produced
byte-identical JSON with empty stderr. No random sampling is used.

### Exact source-distance quantifiers checked separately

Suppose the source forces its active coordinate rows to
`alpha_i+c_i` for constants c_i, the three products use disjoint blocks,
and every satisfying assignment obeys the graph above. Then the ANF of
y has coefficient one on the product of all 3r active coordinates,
for every choice of phases. This remains true after fixing any additional
dummy coordinates. A polynomial p of degree less than 3r, restricted to
the y type and one dummy slice, has even parity on that active cube,
whereas y has odd parity. They therefore differ at at least one point
on every slice. Padding contributes to, and is not removed from, the
denominator. Thus

    dist_H0(p,w) >= 2^(-3r)/J

for every such p and every satisfying w. If the companion construction's
named approximant has total degree at most `r+b`, agrees with a
satisfying assignment on every other type, and uses y=a, it attains this
distance. Therefore, in the nonempty interval `r+b <= d < 3r`, the
claimed equality `Delta_d=2^(-3r)/J` has the correct all-p/all-w order.
Small r with `r+b>=3r` do not instantiate that interval. This argument
by itself says nothing about V_D; that step must use the actual compiler.

## 5. Source comparison and evidence limits

- Ben-Sasson and Viola, [Short PCPs with projection queries, ECCC
  TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/),
  Theorem 2.2, printed pp. 6--7; Section 5.2, printed pp. 14--15;
  proof of Theorem 1.5, pp. 8--9. Reopened this session. They provide the
  exact source interface and its existing exact-assignment application.
  They do not assert this expedition's approximation-converse obstruction.
- Ludovic Patey, [The complexity of satisfaction problems in reverse
  mathematics](https://ludovicpatey.com/media/research/dichotomy-extended.pdf),
  Theorem 3.9, printed p. 9, restates and attributes the
  Horn/dual-Horn/affine/majority closure characterizations to Schaefer.
  This is an attribution in Patey's original reverse-mathematics paper,
  not a direct inspection of Schaefer's 1978 proof. The Horn and dual-Horn
  parts were reopened; the elementary closure proof above is our basis
  and makes the convention
  explicit. The orbit quotient and its compiler application are separately
  derived here, without priority claims.
- Targeted searches used the phrases `translation invariant Horn
  satisfying assignment`, `polynomial degree PCP approximate assignment
  Reed Solomon converse`, and `Boolean degree graph 3-CNF Tseitin`, plus
  Schaefer closure searches. They found the standard closure/gate-encoding
  context but did not establish priority or locate an exact prior statement
  of this source-to-full-proof tradeoff. Novelty remains unknown.

The mathematical decision is narrow: Horn, dual-Horn and type-renamed
versions already collapse to an exact low-degree quotient, so they are
not sources of a hard repair example. General orbit averaging is invalid.
The three-product graph is a concrete way to leave these closed cases
while retaining the fixed-XOR source format. No claim here places that
particular family in the exact image of BV14's machine reduction.
