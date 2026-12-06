# A bounded carry matrix for the full B quotient

Research deduction for the publicly aligned chain of 054. The alignment is a choice of source shifts relative to the public field basis. The fixed 048–050 verifier, its two trees, physical sharing, strict cutoffs, Boolean clauses, and normalization are retained.

## Expand the actual numerator

Write W_j for the first j directions of the ordered base-field space, S_j for its monic vanishing polynomial (S_0(X)=X), h=m+b and v=h+1. The source and constraint spaces are W_h and W_v. Use the product-prefix satisfying assignment with zero padding. Each of its m+1 support flats is a coset of W_l for l=m−i. The canonical interpolant A is a sum of normalized factors

    F_[l,u)(X;p) = S_u(X+p)/S_l(X+p),       0≤l≤u.

For A, u=h. Every translated A read simply translates p. A clause selector has this same form with l=m,u=v, because its selecting m-flat is a coset inside W_v. The range selector similarly has l=h,u=v. The normalization in the actual selector is kept as specified in 049. Repeated literals, input signs and padded clause types are included. A field square in the range expression may be written as a product of two identical factors.

Consequently the outer numerator Q_A of 049, *before* division, is a sum of polynomially many scalar-weighted products of at most four intervals. A direct bound is O(J(m+2)^3) for J=2^b=poly(k). Each interval in each summand ends at or below v. Each expanded summand has ordinary degree <(5/2)·2^v, by the existing selector and root cutoffs. The same bound holds for the sum. Satisfaction gives Q_A=S_v B identically. B has degree <(3/2)·2^v. Work at the honest cutoff from 050 admitting this B; in particular K_B=2^(h+c_src+1) with c_src≥1 suffices. A tighter cutoff requires a separate bound on this very B. Truncating a genuine nonzero high coefficient changes the word.

Use Euclidean quotient by the monic S_v, a linear operation on polynomials. Thus we may take the polynomial quotient of *each expanded summand* and add. The remainders sum to zero, although an expanded summand can have a nonzero remainder. This handles the selector division once for the entire tree. At a virtual root variable X shifted by theta, replace S_j(X) by S_j(X+theta) throughout, including the divisor. Translation commutes with division by the correspondingly translated monic divisor. For example, with uncentered T=S_v(X) and c=S_v(theta), the Euclidean quotient of C_0+C_1 T+C_2 T² by T+c is C_1+C_2(T+c) when the C_i have degree below 2^v. The remainder C_0+c C_1+c² C_2 must be discarded. The centered convention implements the same operation.

## A path makes only a logarithmic number of cuts

For a fixed physical raw row, fix its path shape and fresh choices. The squarefree digit basis consists of products of S_i with individually selected indices; monicity and the distinct leading degrees make it a basis. The 050 rectangular transform splits these basis monomials at the public low dimension. A path freezes one interval at each edge and leaves one interval active. Every frozen or final interval is evaluated at an affine function of the original seed. The proof for repeated mixed paths, the extension field, and translations is in [the path lemma](tower-paths.md). For centered digits use the affine argument of the interval with the corresponding transformed theta added. The base-field root itself can be computed directly in F.

Refine this path partition at v, at the lower and upper endpoints of the at most four input factors, and if needed at v+1 for the single surviving top digit. There are O(1+depth)=O(log k) nonempty segments. If part of a frozen interval is subdivided, applying the appropriate shape-fixed linearized map to its argument gives the new affine evaluation point. Refinement does not add any fresh choices or change the physical reads.

For one segment [l,u) below v, let T be its bottom variable S_l(X), and Y its next boundary variable S_u(X). There is a monic linearized polynomial q with Y=q(T), kernel S_l(W_u), and ordinary degree L=2^(u−l). This follows by equality of monic polynomials with the same simple roots. Within this segment each covering factor contributes exactly

    (q(T)+q(a))/(T+a),      a=S_l(p).

Indeed the original interval telescopes at segment endpoints. Empty coverage contributes one. There are n≤4 factors, with arbitrary repeated or distinct a's. These are **simple linear denominators in the segment coordinate T**, irrespective of the original flat dimensions.

## Local matrix and its compact coefficients

Put R=4, with carry states e=0,...,R. For one segment compute its q-adic expansion

    T^e product_i [(q(T)+q(a_i))/(T+a_i)]
       = sum_j C_ej(T) q(T)^j,             deg_T C_ej < L.          (1)

The left degree is e+n(L−1)≤RL, hence j≤R. Repeated monic division gives uniqueness. If L≤R the entire input has constant ordinary degree and the coefficients can be computed directly. Each has bounded Boolean degree on an affine seed argument. If n=0 and L>R, only C_e0=T^e survives. A short *empty* segment may transmit a nonzero incoming carry.

For L>R and n>0, the following formula evaluates the coefficients without enumerating the L points of a fiber. Put

    H(T)=product_i(T+a_i),     P(Y)=product_i(Y+q(a_i)),
    K(T,Y)=[P(Y)+P(q(T))]/[Y+q(T)],
    J(T,Y)=rem_H (T^e K(T,Y)).

K is the polynomial divided difference of P. Each Y coefficient of J has ordinary T-degree <n; its Y-degree is at most n−1. Then the rectangle in independent coordinates T,Y is

    U(T,Y) = [T^e P(Y)+(Y+q(T)) J(T,Y)]/H(T).                     (2)

To check divisibility, reduce the numerator modulo the full H, retaining multiplicities. It becomes T^e P(q(T)), which is divisible by H because the ith factor q(T)+q(a_i) is divisible by T+a_i. On substituting Y=q(T) equation (2) recovers the left side of (1). The T-degree of its numerator is at most max(e,L+n−1); after division it is strictly less than L. Its Y-degree is at most n. Thus by uniqueness, [Y^j]U is exactly the required C_ej, even away from the graph and at repeated poles. No interpolation in exponentially many Y values is used.

Write N_j(T) for the Y coefficient of the numerator in (2). It is a sum of a constant times T^e, one low-ordinary-degree polynomial times the linearized q(T), and a low-ordinary-degree polynomial. Its Boolean degree after affine substitution is O(1). At each distinct root a of H of multiplicity mu, H and N_j have zero lower Taylor coefficients through order mu−1. The removable value is

    C_ej(a) = N_j^[mu](a)/H^[mu](a),

where the bracket denotes the coefficient of U^mu at a+U. The denominator is nonzero. Let K_j be the polynomial of degree below the number of distinct roots agreeing with these values at the roots of H. Its ordinary degree is at most three. To compute J and these constants, obtain q modulo H by repeatedly squaring T modulo H and combining its O(k) linearized coefficients. Evaluation at the poles and Taylor jets of order at most four use the same coefficients; for nonconstant Taylor orders a linearized q contributes only at powers of two. These operations, small-degree field interpolation, and the short-segment cases cost polynomial time in k. The dense expansion of q of ordinary degree L is unnecessary.

Use the 054 pointwise reciprocal and zero-flag masks (I_s,P_s) in the actual field of the row. Supply

    N_j(T) I_s(H(T)) + K_j(T) P_s(H(T)).                           (3)

At poles this is exact for every draw. It is exact at any other fixed argument except with probability at most 2^(-s). The field-valued H has bounded Boolean degree as the product of at most four affine terms. Composition with H costs a constant factor in Boolean degree. By 054, (3) has degree O(sqrt(k s)+s) at the fixed rates with s=o(k), since the ambient binary field dimension is O(k). A single reciprocal/flag draw can serve all e,j of the same segment. Only a marginal guarantee for each public argument is used.

## Propagate carries, then take the quotient

Start with vector (1,0,0,0,0). Traverse the segments from low index to high. Multiply the state by the 5 by 5 matrix C_ej evaluated at that segment's own affine point. At the algebraic level the input state e represents the incoming monomial T^e at its lower boundary, and the output state j multiplies the monomial Y^j passed into the following segment. Since C_ej has ordinary degree below L, it uses *only* the digits in this interval, and evaluation at the interval's affine point is exactly the path functional on those digits. Indices of adjacent segments are disjoint. This proves the contraction by induction, including when consecutive affine arguments are unrelated off the graph. Triangularity of the digit basis follows from the leading degrees of its monomials. Equivalently the product of the successive local expansions is the unique mixed-radix expansion before applying the path evaluation.

Stop at index v. State j then specifies the entire lower-digit coefficient of S_v^j. By the ordinary-degree bound j≤2 for each expanded numerator term. Drop j=0, move j=1 to the constant top digit, and j=2 to the coefficient of S_v. Higher states give zero *identically* for these terms. These operations perform exact Euclidean division with remainder discarded. Evaluate that last digit at the affine path value of S_v (e.g. via an additional one-digit interval at [v,v+1) in a frozen or live block). If the honest degree cutoff does not include this digit, its pooled coefficient must already be zero for the word to be admitted. No candidate is made admissible by ignoring a genuine high digit. Add the weighted terms. The result in the absence of mask faults is the exact value of the honest B raw row at the prescribed physical cell. There is no inversion at the final field point by S_v.

Multiply the *approximate* matrices by ordinary field arithmetic. Each entry along a product of matrices contributes its degree at most once per segment; sums and the top-digit operation add at most one further affine degree. Thus the represented raw row has degree O((1+depth)(sqrt(k s)+s)). A fixed cell is wrong only if some local entry it uses is wrong. There are polynomially many terms, segments and entries. For every fixed address the probability of a wrong B symbol is bounded by poly(k)·2^(-s); identical reads need no independence. One public polynomial-size description samples each row's coefficients once and uses the same draw (and all its field bits) at every occurrence. The matrix computation concerns a representation of proof rows; it does not modify the verifier gates. At the F root use F masks, or apply an F-fixing binary-linear output projection to a virtual computation. This preserves both the degree and the error bound. See [the full verifier bound](conclusion.md).
