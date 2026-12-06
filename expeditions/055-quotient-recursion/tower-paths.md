# From one ordered flag to the actual mixed recursion

The calculation uses the public ordering of the aligned chain in [054](../054-raw-lift/aligned-tree.md) and the envelope geometry of [050](../050-uniform-recursive-degree/recursive-geometry.md). Fix either root's rate exponent $a$ and a polynomial $P$ of ordinary degree below $2^{k-a}$. The assertion applies in particular to the canonical quotient $B$. All polynomials in this section are formal polynomials over the ambient tower $E$.

Write $W_i=\operatorname{span}(b_1,\ldots,b_i)$ for the original ordered root directions, $S_i=Z_{W_i}$ and $S_0(X)=X$. For $0\le l\le j\le k$ put $D_{l,j}=Z_{S_l(W_j)}$. These maps are monic, binary-linear, and satisfy

    D_(l,j) ∘ S_l = S_j,         D_(i,j) ∘ D_(l,i) = D_(l,j)    (l≤i≤j).

The first equality follows from separability, degree and coincidence of root spaces. For the second equality, compose both sides with the nonconstant $S_l$ and use injectivity of formal polynomial substitution. Consequently $D_{j,j}(X)=X$. The unique expansion of $P(X+\theta)$ as an $E$-linear combination of squarefree products of $S_0(X),\ldots,S_{k-a-1}(X)$ follows from the distinct monic leading degrees $0,\ldots,2^{k-a}-1$. The translation by the virtual root origin $\theta$ is essential. It acts on the polynomial before the flag expansion.

## Induction on a single physical path

At a node of dimension $n$, let $[l,u)$ denote the active interval of original digit indices. The invariant is $u-l=n-a$, with the first $n-a$ actual basis directions equal in order to

    S_l(b_(l+1)), ..., S_l(b_u).

The active digit with original index $j$ is $D_{l,j}(X)$. Initially $l=0$, $u=k-a$. Directions beyond this strict active prefix can change with the selected node. They may affect physical points and parameters but supply no active polynomial digit.

At an internal node set $e=\lfloor n/2\rfloor$ and $v=l+e$. The actual low vanisher is $q=D_{l,v}$. Each active monomial factors into its digits of indices below $v$ at $X$ and its higher digits $D_{v,j}$ at $Y$. Substituting $Y=q(X)$ recovers the monomial, and its low-variable degree is at most $2^e-1$. The high-variable degree is at most $2^{u-v}-1$. These are exactly the unique rectangular coordinates, by monic $q$-adic division. Previously frozen factors enter as scalars. Linearity proves the same assertion for a sum of monomials, retaining all previously frozen parameters.

* On an R edge retain $[l,v)$ and freeze $[v,u)$ at $Y=q(\beta)$, the actual row label. The R child retains the same low directions and its active width is $e$.
* On a C edge freeze $[l,v)$ at the actual column abscissa $\eta$ and retain $[v,u)$. The C child maps the retained directions through $q$, giving $q(S_l(b_j))=S_v(b_j)$. Its active width is $u-v$.

The frozen blocks are disjoint. At the chosen site, add the remaining active interval with its argument equal to the actual physical field point. These blocks partition $[0,k-a)$. Chronological order need not equal increasing digit order; carry computations use increasing original digit indices. On a block $[l,u)$ with argument $x$, every extra cut at $i$ gives the same digit values by taking $D_{l,i}(x)$ as the argument of the upper piece. No new verifier randomness enters the calculation. The geometry of 050 makes the actual point, each frozen argument and each fixed relative leaf offset affine in the seed for the fixed public tag and tape. All $D_{l,i}$ are binary linear on $E$.

The statement covers both R-after-C and C-after-R and allows nonconstant final basis directions because the strict active prefix excludes them. A parent-copy address reached by an R zero tag and a row/column rectangle intersection are the explicit physical aliases in 050. Their exact polynomial values agree by the same rectangular identity. For a randomized approximation one chooses a formula and draw once for each canonical stored physical row (and jointly for the bits of each field symbol), and every alias reads that same value. Fixed offsets use the normalized addressing map rather than fresh row samples. At the root the supplied field is $F$, where $P(X+\theta)$ at $\theta+z$ equals $P(z)$. The field size in a mask construction must match its actual domain. These observations justify evaluating a segment formula on stored cells; they do not by themselves approximate a root polynomial of arbitrary description or bound clause failures.

## Direct finite replay with a nontrivial B root

The attached control constructs the full padded derivative-chain sources at $m=1,2$, with their actual $b=\lceil\log_2(4m+1)\rceil$. It interpolates the zero-padding canonical witness from all Boolean sites, expands every signed three-literal clause selector, includes the off-domain polynomials of the padding tautologies and the translated Boolean-range check, then divides the resulting numerator by $Z_H$. This independently constructs an exact canonical $B$. It evaluates $B(X+\theta)$ in two ways.

1. Repeated *ordinary Euclidean division* by the actual shape vanisher, followed by specialization of the frozen row or column coordinate.
2. A global monic flag-basis conversion followed by substitution of all digit-block arguments given above.

The control checks every root seed, actual R/C path, fresh tag and relative offset at leaves for the named fields, including the root base-field restriction, both physical alias types and extra subdivisions of the digit intervals. Its saved output gives the sizes and counts. The small fields use $a=1$ and reduced slack solely to test the algebra. They do not instantiate the fixed rate/slack hypotheses for the asymptotic rounding guarantee. The dense reference deliberately bypasses the symbolic segment approximation, so its agreement checks the geometry and ordinary-quotient semantics independently of the new carry formula.

## End-to-end segment transfer on the first full source

[check_chain_transfer.py](check_chain_transfer.py) takes the $m=1$ padded chain and separately expands the actual numerator into its translated flag terms. The unit, all four forbidden parity triples, three padding tautologies, and the range check contribute 149 term selections and 93 nonzero pooled products. It splits each product at its endpoints, at the actual frozen and live argument boundaries, and at $h+1$. For widths above four in *field points* it uses the compact WideEntry formula with exact inverses and the removable-value patch. Smaller intervals use ordinary Euclidean chunks. Each original digit is evaluated on the corresponding shifted argument, with the $\theta$ translation paid separately on every block. The $h+1$ contraction takes the quotient of the pooled numerator by lowering its top power by one. The dense canonical $B$ and direct recursive specialization from the preceding control provide the independent reference.

All 12,032 visits, 1,280 parent-copy checks and 1,280 row/column occurrence checks agree. The compact formula encounters 98 pole inputs and 4,334 regular inputs across distinct cached entries. There is a nonzero quadratic numerator carry at 2,676 distinct path-argument tuples, and omitting the top shift changes 2,684 results. These numbers use different denominators: inputs to single transfer entries versus tuples for the entire path contraction. This is an exact arithmetic control, with ordinary and optimized Python output identical. The randomized error and degree bounds require the written estimates.

A separate bounded diagnostic exercises the approximate entries at five named seeds and zero relative offset. It uses four explicit coefficient lists (including the all-zero control), the absolute traces of spaced-exponent power masks in the actual tower, the conditional reciprocal value from 054, and the same projection onto $F$ at the root. It draws no statistical inference from these choices. On each run 155 read occurrences resolve to 55 stored field cells, with 100 aliases; both R/0 parent-copy and C-to-R/1 rectangle mappings read one canonical stored answer even when that answer is wrong. The four runs respectively produce 85, 59, 20 and 20 incorrect read occurrences. Each mismatch is charged to at least one observed mask miss on a nonzero denominator; all 136 cached zero-denominator entry cases remain exact. These are raw symbol-read counts, rather than actual Boolean clause failure counts.
