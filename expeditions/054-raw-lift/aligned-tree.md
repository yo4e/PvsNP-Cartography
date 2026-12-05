# The recursive A tree for a public ordering of the chain

Use the same recursion, basis-prefix rule and physical aliases as [050](../050-uniform-recursive-degree/recursive-geometry.md), with a specified source layout. In the fixed public field basis take the chain directions in the order alpha_m through alpha_1, followed by the type bits and then the slack bits. Equivalently choose the shifts in the structured instance in this reversed alpha order relative to the existing public basis. This is a witness-independent choice within the structured interface. The two-root conclusion does not need this choice. The following result for the descendants does.

Let W_j be the span of the first j directions, h=m+b, and G_i=p_i+W_(m-i) the support flat for active type i. The source domain is W_h. Inside the virtual RS tree translate the domain and p_i by theta as specified in 038. The monic subspace polynomials of an ordered basis b_1,... obey

    Z_(j+1)(T) = Z_j(T) [Z_j(T) + Z_j(b_(j+1))],    Z_0(T)=T.

For 0≤l≤v define the polynomial block F_[l,v)(X;p)=Z_v(X−p)/Z_l(X−p), interpreted by exact polynomial division. The empty block is one. Its product expansion has one affine factor Z_j(X−p)+Z_j(b_(j+1)) per l≤j<v. Its ordinary degree is 2^v−2^l. Up to its known normalizing constant, each summand of the chosen root is one such block with l=m−i and v=h. Both this product structure and the public ordering matter. Generic products of low-degree polynomials do not have the splitting property below.

## Exact rectangular identity

At an internal node of dimension n write e=floor(n/2), q=Z_e. The inherited active block indices satisfy v≤n−a where a is the rate exponent. This prefix is public even when the last basis vector varies. Split each block at e, taking its intersection with the low and high ranges, with empty intersections equal to one. For j≥e,

    Z_j(T)=Z_(q(W_j))(q(T)).

Indeed both sides are monic with the same simple roots (the preimage of q(W_j) is W_j). The column basis starts with q(b_(e+1)),..., so the high factors form precisely a block in the column flag with indices max(l−e,0), max(v−e,0) and center q(p). The low block has indices min(l,e), min(v,e) and center p in the row flag. Hence the bivariate lift of a block is

    low(X;p) · high(Y;q(p)).

Substitution Y=q(X) gives the original polynomial. The X-degree of low is strictly below 2^e, and the Y-degree meets the inherited quotient cutoff since v≤n−a. The uniqueness of the q-adic expansion identifies this with the actual rectangle of the recursive proof, including values away from its graph.

An R edge freezes Y at its prescribed parameter and keeps the low block active. A C edge freezes X and keeps the high block active. The inherited upper indices fit the new ordinary cutoffs because n_R−a=e and n_C−a=n−e−a. Each center stays fixed for the term and the shape. After j edges there are at most j frozen factors of this block form and one live block. Linearity of the genuine recursive extension permits summing the m+1 separately lifted summands. The 050 affine-geometry lemma applies directly to each frozen argument and each final abscissa as a function of the root seed at a fixed tag or tape.

## Approximate the shared rows

At an argument where the denominator vanishes, the exact block equals the public ratio Z'_v/Z'_l, by formal differentiation. Elsewhere it equals the ordinary ratio. Apply the [reciprocal masks](canonical-root.md) in the ambient field E to an affine denominator, multiply by the affine numerator, and use the fallback indicator times this public constant. Each block has pointwise symbol error at most 2^(-s) and Boolean degree O(sqrt([E:F2] s)+s) for the regime 1≤s=o(k). The tree has depth h_A=O(log k) and the fixed-rate tower has [E:F2]=O(k). Multiplying all block approximants for a term and adding the terms thus gives

    row degree ≤ O((h_A+1)(sqrt(k s)+s)),
    pointwise probability of a wrong symbol ≤ (m+1)(h_A+1)2^(-s).

Use a formula/draw once per physical canonical row. A second occurrence, a parent copy or a row/column alias reads that same row. Field bits for a symbol are coordinates of the same draw. At the actual root use the base-field formula so the supplied word lies in F; the virtual embedding agrees with evaluation of the translated honest polynomial. No independence between repeated reads is needed. A union bound over the polynomial number of actual raw reads controls the expected A-tree rejection probability. The root and B construction can share the root masks. Add any of these nonnegative error counts with their desired public weights before fixing one draw by averaging. At s=floor(sqrt(m))+O(log k), constants in the logarithmic term absorb polynomial charges, and the resulting degree is O(k^(3/4) log k)=o(k). The known lower bound on Delta_d from 053 permits a charged target at most Delta_d.

This constructs the A-tree raw rows down to the shared leaves for this public ordering. The [gate completion](gate-completion.md) handles their actual Boolean circuits. Filling the B descendants with their honest values would retain small error and can require high degree: no sublinear bound for those rows is supplied here. The unrestricted full-proof upper bound from 053 still stands.

## Where multiplication breaks

The rectangle transformation need not preserve products. For q monic of ordinary degree Q=2^e≥2 and a parent cutoff above Q, take X^(Q−1) and X. Their individual rectangles are X^(Q−1) and X. The rectangle of their product is Y+(X^Q−q(X)), whose X-degree is below Q. It disagrees with their naive product whenever Y differs from q(X). The [first carry calculation](first-carry.md) handles two translated prefix-flat factors ending at a common split. The B quotient contains products of translated A terms, in addition to a formal division. Even complete A rectangles and a close B root do not implement its recursive continuation by gatewise multiplication. This is the specific missing step on the aligned diagnostic family.
