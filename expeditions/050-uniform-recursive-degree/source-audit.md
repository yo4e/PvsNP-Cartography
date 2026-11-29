# Source and adversarial audit: uniform recursive degree bridge

Date: 2026-11-29 night. Repository checkpoint: d56c9f3147b220afb4f5999b7e149c966d2017e2. Roles: source auditor and skeptic. This is an archived internal same-model source/skeptic branch audit. The lead inspected it and integrated the final claims; it is not independent external review.

## Assessment

The proposed construction survives this audit, subject to stating its actual invariants and using the specified Boolean implementation. A uniform public envelope supplies common auxiliary constants in polynomial time. Fixed low-prefix vanishers and affine node parameters preserve a joint polynomial filtration, not merely the degree at each fixed node. A linearized Lagrange leaf check gives the same Reed–Solomon membership predicate on every supplied leaf word, with honest gate degree at most raw degree plus the rate exponent.

This is an explicit variant of the existing source038 compiler. The source does not promise its new degree property or prescribe this gate graph. No new complexity lower bound, approximation-stability theorem, or novelty claim follows.

## Primary documents reopened

| Document | Precise location and relevant content |
|---|---|
| [Ben-Sasson–Viola, Short PCPs with projection queries, TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/) | Section 6, printed pp16–21: characteristic-two ambient field, affine RS domains, recursive rates, shared cells, and complete leaf membership tests. Definition 6.2, pp18–19, allows auxiliary vectors satisfying joint binary independence. Equation (8), p18, is the q-adic identity. |
| [Ben-Sasson–Sudan, Short PCPs with Polylog Query Complexity](https://people.csail.mit.edu/madhu/papers/2005/rspcpp-full.pdf) | Lemma 6.13, printed p591: universal agreement constant, arbitrary product sets in the ambient field, degree conditions d1≤|A|/4 and d2≤|B|/8. The constant does not depend on field size. |
| [Carlet, Boolean Functions for Cryptography and Coding Theory](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf) | Section 2.2, printed pp62–63, Proposition 6: canonical univariate binary exponent weight equals vectorial Boolean degree. The following paragraph identifies binary linear and affine maps with linearized polynomials and their translates. |

Source corrections retained from source038: in the displayed row basis, the parent copy has final selector zero, despite the opposite test printed in Section 6.3. The correct column basis is the image of the high basis from Definition 6.2; Section 6.3's displayed low indices cannot be used. Row and column aliases remain single physical cells.

## 1. Uniform field and auxiliary construction

Fix a constant a≥3 and root dimension k>2a. Write

    h = 1 + floor(log2(k−2a)).

At a node of dimension d>2a, let l=floor(d/2). Its row and column dimensions are l+a and d−l. Thus every shape has depth at most h.

Choose a characteristic-two field E containing F=GF(2^k), with binary dimension m a power-of-two multiple of k and

    m ≥ max(k+a+1, k+1+ah).

Use the least such multiple. Then m<2·max(k+a+1,k+1+ah)=O_a(k). Common shape auxiliaries are required only at internal nodes. To retain the source's unused leaf labels literally, complete each leaf's actual origin and basis to a further a independent directions by binary elimination. These labels are never queried or used in a polynomial or predicate, and no seed-degree claim is made about them. Since each leaf has d+1≤k+1 existing independent vectors and m≥k+a+1, that completion always exists. The same bound meets the source's strict ambient-size requirement |E|>2^(k+a). Finitely many smaller k can be handled directly.

The extension is deterministic in polynomial time from an explicit representation of F. At each quadratic stage in a field K, compute absolute traces of a binary basis until finding c with trace one, then adjoin a root of T²+T+c. The trace is a nonzero binary linear functional; the image of u↦u²+u is precisely its trace-zero kernel. Thus a basis element works without enumerating field elements. Iterating builds an explicit tower and a compatible F-linear basis of E. Take a first-stage generator theta outside F for the root shift.

For every shape S, maintain a binary subspace W_S containing every possible node origin and basis vector at that shape. Initially

    W_empty = span_2(theta,F),     dim(W_empty)=k+1.

At S, choose a public a-tuple C_S=(c0,...,c_(a−1)) independent modulo W_S. Greedily scan an ambient binary basis and apply Gaussian elimination. This examines O(m) vectors, not exponentially many nodes.

Let q_S be the vanisher of the low prefix. Define

    W_SR = span_2(W_S,C_S),
    W_SC = q_S(W_S).

The row envelope contains beta, the old low directions, c1,...,c_(a−1), and c0+beta. The column envelope contains q_S(b0) and every q_S(high direction). The kernel of q_S on E is exactly its low subspace: the vanisher has those 2^l distinct roots and degree 2^l. Since that low subspace lies in W_S,

    dim(W_SR)=dim(W_S)+a,
    dim(W_SC)=dim(W_S)−l.

Consequently dim(W_S)≤k+1+a·depth(S). The chosen m permits all required auxiliary choices. The full binary shape tree has at most 2^(h+1) nodes, hence polynomial size. Each subspace polynomial can be formed from its basis by repeated

    q_new(X)=q_old(X)^2+q_old(b)q_old(X).

These are polynomial-time public computations.

Independence propagates explicitly. A row dependence among its origin beta, old low directions and appended directions becomes a dependence among beta, the low directions and C_S; independence modulo W_S forces the auxiliary coefficients to vanish, followed by the remaining coefficients. For a column, a dependence of the images would lie in ker(q_S), contradicting independence of the parent origin, low basis and high basis. No origin enters its own direction span.

For two rate exponents a_A,a_B, choose a single E using the maximum bound and construct the two envelope families separately, with their tree IDs included in public shape data.

## 2. What is actually shape-fixed

With common C_S, all basis vectors except possibly the final one are fixed at a shape. A row retains the fixed low prefix, appends fixed c1,...,c_(a−1), and appends the possibly varying vector c0+beta last. A column applies fixed q_S to the high suffix and retains the possible varying vector last.

This alone is not the affine proof. One must also maintain the coordinate-token invariant:

> Whenever the final direction depends on the seed, its coordinate slot is a fresh control bit fixed on the normalized row or tape. Columns preserve that final slot; a row replaces it by a fresh fixed slot.

Initially all root directions are fixed. Thus a variable root coordinate is never multiplied by a variable final basis direction. All origins, actual points, row parameters q_S(beta), and column parameters c0+low(u)+aux(A') are affine in the root seed on every fixed tape and normalized row. A fixed leaf offset only complements or changes fixed token values. Canonical alias routing fixes the terminal shape independently of the seed, as in source038/048.

A useful correction to the motivating concern: even arbitrary node-dependent auxiliary choices satisfy the weaker invariant that the first d−a basis directions are shape-fixed. At an internal node, l≤d−a. A row keeps the fixed low prefix of length l, exactly d_R−a. A column retains fixed images of the high prefix of length d−a−l, exactly d_C−a. Thus its low q is already shape-fixed while recursion continues. The common-envelope choice still does essential work: arbitrary auxiliary values can have uncontrolled seed dependence, whereas public constants give affine parameters. The abstract varying-q example from 049 must not be called an actual BV-tree counterexample.

## 3. Joint honest polynomial, including frozen parameters

Use total binary exponent weight for a multivariate polynomial:

    weight(X^i T1^e1 ... Tt^et) = wt_2(i)+sum_j wt_2(ej).

Maintain, at every shape S, a polynomial P_S(X;T) with coefficients in E independent of the seed, total binary weight at most r, and active ordinary degree below 2^(d−a). The variables T record all previously frozen row or column parameters.

For each fixed monomial T^e, its X-coefficient polynomial has binary weight at most r−wt_2(e). The fixed-q filtered basis argument from 049 applies to this coefficient separately. Expand in X^i q_S(X)^j, with i<2^l and j<2^(d−l−a). The q-adic coefficient pair has wt_2(i)+wt_2(j) no larger than the old X-weight budget. Hence the resulting Q_S(X,Y;T) still has total weight at most r.

This coefficient argument is necessary: a proof only about fixed specializations of T would not control the jointly varying family.

For a row child, substitute a new formal parameter for Y and later evaluate it at q_S(beta); X stays active with cutoff 2^l, exactly the row cutoff. For a column child, substitute a new formal parameter for X and later evaluate it at its affine column label; Y becomes active with cutoff 2^(d−l−a), exactly the column cutoff. Old parameters retain their affine evaluations.

At the end, every formal variable is replaced by an affine function of the original seed. A monomial of weight w is a product of w affine/Frobenius-linear factors, so its Boolean degree is at most w. All honest raw bit rows therefore have degree at most r, without a multiplicative loss per level.

For the F-to-E root step, use the same canonical polynomial P, with ordinary degree below |F| and therefore below |E|, before translating it to P(X−theta). Its exponent weights remain the same over E; the translation cannot increase Boolean degree. This does not license an arbitrary extension of a function known only on a subspace.

This argument establishes existence of an honest proof with bounded row degrees. It does not assert polynomial-time construction of an exponentially long proof or polynomial-size expanded representations of P_S.

## 4. Exact leaf predicate and its gate degrees

Let a recursive leaf have dimension b≤2a, put ell=b−a and D=2^ell. For k>2a, the recursive leaf dimensions exceed a, so these are positive integers. The fixed first ell basis directions span a public subspace U; ell<b ensures exclusion of the possibly variable final direction.

Enumerate queried points by their actual offset slots. Choose the D slots with only the first ell offset bits nonzero as anchors. They form x0+U. No seed-dependent absolute reordering is needed.

Write

    Z_U(T)=sum_(j=0)^ell b_j T^(2^j),       b_0≠0.

For an anchor u_i∈U, its Lagrange polynomial is

    L_i(T) = Z_U(T)/((T−u_i)b_0)
           = sum_(j=0)^ell (b_j/b_0)(T−u_i)^(2^j−1).

The identity follows from Z_U(T−u_i)=Z_U(T), and b_0=Z'_U is the nonzero constant derivative. For each other offset t check

    y_t + sum_i L_i(x_t−x0)y_i = 0.

This is equivalent to degree-<D RS membership for every supplied word y. Distinct anchors guarantee uniqueness of the interpolant; no condition on honest y values is used for semantic equivalence.

All b_j/b_0 are precomputed constants. Put H_0=1 and H_j=H_(j−1)^2(T−u_i). Implement squaring and constant multiplication as binary linear maps. Then every public coefficient gate has degree at most j≤ell, and multiplying by an honest answer of degree at most r yields degree at most r+ell≤r+a. Boolean multiplication must use its bilinear implementation; squaring must use its linear implementation. XOR chains do not increase the degree bound.

Perform the zero test only after computing the complete field residual. Its honest bit inputs are zero, so its honest comparison gates and the final conjunction gates are constant. Public seed pins have degree one.

A simpler fallback is the Vandermonde determinant expanded along its single proof-value column. This is exact on all words and bounds honest gates by r+binom(D,2). The linearized Lagrange implementation above gives the sharper r+a bound.

## 5. Soundness, sharing and enlarged alphabet

No new soundness theorem is needed for the changed leaf gate graph. For every actual public seed and every supplied leaf word it computes exactly the same field membership predicate. The routing and cell aliases remain unchanged. Wrong public seed pins remain covered by source038's paired clamp-unit charge; they must not silently be treated as honest inputs for arbitrary Boolean assignments.

The source038 single-node derivation uses the arbitrary-product-set agreement lemma and only row/column dimensions and rates. Its constant K_a=2^a+3(1+c0), and the estimate

    root distance ≤ (2K_a)^h · original verifier rejection

survive enlarging E. The outer ACSP remains over F. The F/E code distances agree exactly: extending P to P(X−theta) gives one direction; applying an F-linear retraction E→F coefficientwise to Q(theta+X) gives the other without increasing degree.

All symbol arithmetic must be charged at m bits, not k bits. Since m=O_a(k), the public descriptions, Boolean circuit and number of row tags remain polynomial in k. The physical address width is still k+O(log k). The number of Boolean clauses may change, so retain the soundness budget as gamma/M for the actual compiled M rather than copying an obsolete numerical clause gap.

## 6. Exact minimum-degree bridge

For a satisfiable source instance x, let r_*(x) be the minimum ANF degree of a Boolean satisfying assignment to its structured source CSP. Let d_*(x) be the minimum, over all perfectly accepting proofs of this specified Boolean compiler, of the largest normalized Boolean proof-row degree. Include root raw rows, used internal rows, seed pins and gate rows; unused rows may be set to zero.

Let c_sel be the largest clause-selector codimension, and define

    D0(r)=max(c_sel+3r,1+r).

Using the established 049 canonical A/B and outer-gate bounds together with the construction above gives

    r_*(x) ≤ d_*(x)
           ≤ D0(r_*(x)) + max(a_A,a_B,1).

The upper direction chooses a minimum-degree satisfying assignment, its canonical interpolant A and forced quotient B. The raw A/B bounds are r and D0(r), the outer gates have degree at most D0(r)+1, and recursive leaf gates add at most their fixed a. No efficient algorithm finding that minimizing assignment is asserted.

For the lower direction, take any perfectly accepting Boolean proof. All pin constraints force the public seed bits; gate equivalences force the intended decisions. Every enumerated field test therefore accepts. The RS distance estimate with rejection zero forces both roots to be codewords. This uses the arbitrary-proof statement, not the honest construction.

Keep source038's strict ordinary-degree cutoffs 2^(l0+1) and 2^(l0+c_src+1), field |F|=2^(l0+s0), and slack s0≥c_src+12. The residual has degree below |F|/4. Since it vanishes on every point of F, it is formally zero. Its restriction to H0 supplies a Boolean satisfying assignment w. Affine input restriction and a binary linear output functional taking 1 to 1 show deg(w)≤the maximum root-row degree≤d_*(x). This does not require an arbitrary accepted A to equal the canonical interpolant of w.

## 7. A necessary robust consequence of actual clause failure

There is also a reverse implication for actual low clause failure. It uses the existing source soundness argument and does not assume closeness to a chosen honest proof.

Let N=|F|=2^k. For a consistent global Boolean row tuple Pi, define

    V(Pi)=sum_over_clauses #{z: that clause fails under Pi at seed z},
    epsilon=V(Pi)/N.

Thus epsilon is the sum of the clause failure probabilities. If v is instead the average over the M clauses and N seeds, epsilon=Mv. This factor must not be omitted.

The paired pin charge and ordinary gate/output clauses give

    correct-field-verifier rejection
       ≤ ordinary-clause failure sum + (pin-clause failure sum)/2
       ≤ epsilon.

For the two roots put C_i=(2K_(a_i))^(h_i). The arbitrary-proof RS distance estimate gives closest F-code polynomials A*,B* with symbol distances

    delta_A ≤ C_A epsilon,      delta_B ≤ C_B epsilon.

This uses the F/E distance identity; it does not assume that the arbitrary supplied roots were codewords. Their low ordinary-degree cutoffs are the same as in the exact lower argument.

Let t_A and t_B count the outer root reads, including repetitions. Each read is a translation of the uniform field seed and hence a permutation. Replacing supplied roots by A*,B* changes the outer residual at a fraction of seeds at most t_A delta_A+t_B delta_B. Therefore its rejection fraction is at most

    (1+t_A C_A+t_B C_B)epsilon.

If this is strictly below 3/4, the ordinary-degree bound below N/4 forces the rounded residual to be formally zero. Consequently w=A*|H0 is a genuine Boolean satisfying assignment.

Suppose every supplied row has Boolean degree at most d. Choose a fixed binary linear functional lambda:F→F2 with lambda(1)=1. If v_A is the supplied raw root word, then

    p=lambda(v_A)|H0

is a Boolean polynomial of degree at most d. Agreement v_A(h)=A*(h) implies p(h)=w(h), so

    dist_H0(p,w) ≤ (N/|H0|)delta_A
                 ≤ 2^s0 C_A epsilon.

No uniqueness of the rounded codeword or canonical-interpolation assumption is required. The argument proves existence, not an efficient decoding algorithm.

For satisfiable x, define Delta_d(x) as the minimum distance between a degree-at-most-d Boolean polynomial on H0 and some satisfying source assignment. Let V_d(x) minimize the raw violation count V over degree-at-most-d consistent Boolean row tuples. Since this is a finite optimization, a minimizer exists. Under

    (1+t_A C_A+t_B C_B)V_d(x)/N < 3/4,

one obtains

    Delta_d(x) ≤ 2^s0 C_A V_d(x)/N.

The same small-violation hypothesis, when imposed before knowing x is satisfiable, itself proves satisfiability. This is a necessary condition for actual low-violation completeness. It supplies no converse from a near satisfying assignment to a low-violation full proof. General nonuniform clause weights would require their own charge constants; the displayed formula is for the raw count just defined.

Equivalently put B_read=1+t_A C_A+t_B C_B, tau=3/(4B_read), and L=(N/|H0|)C_A. Splitting into V_d/N≥tau and V_d/N<tau proves the unconditional necessary inequality, for satisfiable x,

    V_d(x)/N ≥ min(tau, Delta_d(x)/L).

For the uniform average over clauses and seeds, its left side is M times that average. The strict rounding threshold does not cause an endpoint gap: the first case includes equality at tau.

## 8. Prior-art scope and the next mathematical question

BV14 Theorem 2.2, printed pp6–7, already gives variable addresses (alpha,beta) XOR S_i(beta), with signs depending on beta. Its Theorem 1.5 proof, pp8–9, explicitly enumerates the polynomially many beta values.

Consequently an exact degree-r source assignment yields, for each fixed beta, a degree-at-most-3r clause-violation polynomial in alpha. A proposed fast exact counting or satisfiability algorithm can be applied directly to this interface, with its own coefficient and time budget. The full recursive bridge should not be presented as creating a new exact-assignment hierarchy lower bound.

The new bounded target is the relation between source-assignment complexity and the complete accepting proof, including its recursive and gate rows. Section 7 gives a necessary robust condition directly from the actual violation objective. The unresolved frontier is the converse: does an approximate assignment or another low-complexity object yield a full proof that performs well under the actual clause-violation objective, with the weights and normalizations explicitly charged?

Exact interpolation supplies no such guarantee. The 049 one-site example already shows severe propagation of one assignment error. A sufficient union-bound budget on gate or raw-row approximation is not a necessary characterization of low clause failure. The failed implication from gate error to required clause failure remains failed.

A direct obstruction affects the most obvious converse construction. Let p be a Boolean nonsatisfying assignment, let A_p be its canonical interpolant, and divide its formal residual numerator by Z_H:

    Q_p = Z_H B_floor + R,       deg R<|H|=S.

The assignment is nonsatisfying, so Q_p is nonzero at some point of H. Hence R is nonzero. The canonical pair (A_p,B_floor) has outer residual R, which rejects on at least 1−(S−1)/N>1−S/N of the field, even if p is close to some satisfying assignment. This rules out that canonical quotient extension as a general robust construction.

It does not lower-bound the optimum over other B words or complete proof rows. For example, the unconstrained word B_rat(z)=Q_p(z)/Z_H(z) for z outside H makes the outer residual zero off H; values on H may be arbitrary. That word can fail the RS or row-degree requirements, so it is not a proposed full-proof construction. It is an explicit reason that the canonical rejection calculation must not be promoted to a statement about the minimum V_d.

## Adversarial checks and explicit failure modes

1. Fixed-node estimates alone are insufficient. The repaired proof keeps every frozen parameter formal until affine substitution.
2. Arbitrary pointwise auxiliary selection has no seed-degree guarantee. The repaired choice is public per shape and uses only polynomial-size envelopes.
3. Fixed low q does not by itself make points affine. The final-direction token invariant is indispensable for the claimed public gate degree.
4. Enlarging a field does not automatically preserve functional degree. Here it works because the same canonical polynomial has degree below both field sizes.
5. The leaf predicate is exact for all supplied words, while its small gate-degree bound is an honest-proof statement. These quantifiers must not be conflated.
6. The determinant fallback is linear in proof values only when expanded along the proof-value column. The sharper construction avoids that issue explicitly.
7. The old varying-q example q_z(X)=X²+(alpha+z1)X, P=X² produces alpha*z2+z1*z2 after X=z2,Y=0. It refutes a general specialization argument, not this fixed-q BV construction.
8. Replacing a Frobenius linear circuit by generic field squaring can create unnecessarily high-degree intermediate Boolean gates. The compiler specification matters.
9. Perfect acceptance gives the lower bridge only after charging both RS roots and the residual's ordinary-degree slack. Mere ACSP evaluation without those code bounds is insufficient.
10. Finite experiments, including the sibling's small-field gate checks, are supporting implementation checks, not the proof of the uniform statements.

## Actual legal varying-auxiliary counterexample

The source's freedom to choose auxiliaries does permit high honest row degree even though the low q stays fixed. Here is a concrete symbolic construction; the lead separately implemented the archived finite check.

Use k=8,a=3 and an E/F quadratic tower, with F's binary basis labeled 1,2,...,128 and theta=256. Labels here denote binary coordinate vectors in the tower representation. Set the root's fixed auxiliaries to

    c0=512, c1=1024, c2=2048.

For the first row child, write beta=theta+v1·16+v2·32+v3·64+v4·128 and g(v)=v1v2v3v4. Its dimension is seven, so it is still internal. At this node choose

    c0'(beta)=4096+g(v)·1,
    c1'=8192,
    c2'=16384.

The three leading coordinate vectors are independent modulo the envelope spanned by the root basis, shift and root auxiliaries. Adding g(v) times the low direction 1 preserves this independence for every node. This is a legitimate per-node auxiliary rule.

Take external root word P(x)=x; its virtual polynomial is P_tilde(X)=X+theta. Both q-adic decompositions along RR have Q(X,Y)=X+theta. Fix the first R fresh chunk to zero and the second R fresh chunk to (0,0,1). The second row child has dimension six and is a leaf. Its inherited point gives the value

    theta + 4096 + g(v)·1 + z1·1 + z2·2 + z3·4.

One output coordinate has Boolean degree four. The virtual root's degree is one. Both low vanishers are fixed.

The same pattern inserts the product of the first row label's ceil(k/2) free bits into an actual second-row extension value whenever the first row remains internal. It refutes a uniform degree bound based only on fixed low vanishers and legal pointwise auxiliary selection.

A rejected preliminary proposal placed c0(beta) at the root. That is invalid: the root is a single parent and must use one auxiliary tuple shared by all its row children. Moving the dependence to the first-row node repairs the source fidelity. This distinction should be retained in the graveyard record.
