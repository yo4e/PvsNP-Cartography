# A pointwise approximation to the selected Reed–Solomon root

Status: written deduction, internally attacked, novelty unknown. The construction targets the all-ones anchor of the derivative-chain source in 052–053. The error metric counts unequal field symbols. A single choice of coefficients defines shared Boolean rows at every address.

## A reciprocal with a tunable error probability

Let $F=\mathrm{GF}(2^k)$ for $k\ge3$. Use the convention $I(0)=0$ and $I(y)=1/y$ otherwise. Choose integers $2\le a<k$ and $s\ge1$. Define

    e = sum of 2^(ja) for 0 <= j <= floor((k-1)/a),
    h = ceil(k/a).

The k-bit word for e has h ones. Successive ones in cyclic order are at most a positions apart, including the wraparound interval. Also $2\le h<k$. Let $c_1,\dots,c_s$ be independent uniform field constants. For one c put

    g_c(y) = Tr(c y^e),            u_c(y) = g_c(y) I(y).

The bit g has Boolean degree at most h. The absolute trace expansion gives powers whose exponents are cyclic rotations j of the k-bit word e, since positive exponents are reduced modulo $2^k-1$ on the nonzero field. Every rotated exponent has h ones and is at least 3. Thus u has a polynomial expression on the **whole field** obtained by replacing each rotated $y^j$ by $y^{j-1}$ with the same coefficient. Both expressions vanish at zero. Coincident rotations only add their coefficients. If $\nu_2(j)$ counts trailing zeros, then

    wt(j-1) = h-1+ν_2(j) <= h+a-2.

Frobenius is binary linear and a product of r Frobenius powers has Boolean degree at most r. This proves the degree bound for u. The low-degree expression evaluates u without a reciprocal gate.

Form a bit P and a field word U using the same drawn coefficients.

    P(y) = product_(j=1..s) (1+g_j(y)),
    U(y) = sum_(j=1..s) u_j(y) product_(i<j) (1+g_i(y)).

On any nonzero y with some successful mask $g_j=1$, the first successful mask supplies $1/y$ and $P=0$. When every mask is zero, $U=0,P=1$. At zero this latter pair is always exact for $(I(0),1_{y=0})$. For each **fixed** nonzero y, multiplication by $y^e$ permutes the field, and the absolute trace onto the binary field is a nonzero linear functional. The probability that all s masks vanish is exactly $2^{-s}$, including when k is even. This argument requires neither uniformly distributed inputs nor independence between errors at different addresses. It gives

    deg U <= sh+a-2,       deg P <= sh.

For $1\le s=o(k)$, eventually $a=\lceil\sqrt{ks}\rceil<k$. Then $sh+a\le 2\sqrt{ks}+s+1$. For any named finite parameters the exact inverse of degree $k-1$ is also available. The bounds here are upper bounds. Algebraic immunity of a single Boolean trace component of inversion is a different quantity.

The construction admits an explicit polynomial-size randomized description in k and s. Computing the h Frobenius factors of each power uses binary-linear squarings and field products. Each shifted-down exponent uses at most $h+a-2$ factors. The trace expansion of u needs at most k such terms. All Boolean coordinates use the same field coefficients and can be evaluated with binary field arithmetic. Fixing the randomness gives a specific tuple. For a specified public distribution on addresses, averaging proves existence of a draw attaining the stated expected error bound. This existence argument does not provide a deterministic polynomial-time search for the best draw.

The cyclic exponent and the degree estimate for one mask have a direct predecessor in Nawaz, Gong and Gupta's bounds for low-degree multiples of inverse trace components. Here independent random coefficients give a pointwise guarantee for the full field symbol. The [prior-art audit](barrier-audit.md) and [exact mask limit](mask-limit.md) delimit the claim.

## The removable singularities of the canonical anchor

Embed the chain's source cube as $H_0\subset F$, of dimension $m+b$, $b=\lceil\log_2(4m+1)\rceil$. The canonical Boolean witness has row $f_i(\alpha)=\prod_{j=1}^i\alpha_j$ at variable type $i=0,\ldots,m$ and zero padding. Its support is the disjoint union of affine flats

    G_i = { type i, first i alpha coordinates equal to 1 }.

Write $Z_U(X)=\prod_{u\in U}(X-u)$. For an affine binary flat U, $Z_U$ is affine linearized and its formal derivative $d_U$ is a nonzero constant. Indeed a subspace vanisher is obtained by the induction $L_{U+\langle v\rangle}=L_U^2+L_U(v)L_U$, followed by translation for an affine flat. Separability gives the nonzero derivative. Define

    c_i = d_(G_i) / d_(H0),         A_i(X) = c_i Z_(H0)(X) / Z_(G_i)(X).

Each denominator divides the numerator as a formal polynomial. At a point in $G_i$, differentiation of $Z_{H_0}=Z_{G_i}(A_i/c_i)$ shows $A_i=1$. At the other points of $H_0$ the quotient is zero. Its ordinary degree is below $|H_0|$, so $A=\sum_i A_i$ is the unique interpolant with that cutoff and is an admissible A root in 050. This explicitly chooses the canonical off-domain extension among those allowed. For row 0 the empty product is one. For row m its flat is a single point, which the same formula handles.

For each $i$ use a pair $U_i,P_i$ drawn as above and form the global word

    v_A(x) = sum_i [ c_i Z_(H0)(x) U_i(Z_(G_i)(x)) + P_i(Z_(G_i)(x)) ].

On a zero denominator, the bracket is exactly one for every draw. On a nonzero denominator, any successful mask gives the correct quotient and removes the additive bit. Each bracket fails at a fixed x with probability at most $2^{-s}$. A union bound and the affine degree of the two vanishers give

    Pr[v_A(x) != A(x)] <= (m+1) 2^-s              (every x),
    deg_2 v_A <= sh+a-1.

Independence of coefficients between different flats is optional. One may reuse the same s coefficients everywhere, including at repeated addresses, since the union bound only needs the marginal guarantee. In particular some draw achieves relative symbol distance at most $(m+1)2^{-s}$ for uniformly sampled x. If that bound is less than half the RS minimum relative distance, A is the unique nearest codeword to that draw.

At $t=\lfloor\sqrt m\rfloor$, $d=t+b+1<m$, 053 gives $(2^{-d}-2^{-m})/J\le\Delta_d$, with $J=2^b$. Taking $s=\lceil\log_2((m+1)J/(2^{-d}-2^{-m}))\rceil$ gives distance at most $\Delta_d$. It costs $s=t+O(\log k)$ and $O(k^{3/4})$ Boolean degree at fixed field slack, which is sublinear and eventually below the m-bit final row's exact degree. Thus this draw really is a noncodeword: v_A differs from A by that exact-degree restriction, and no other RS word can lie within the chosen distance of A. The degree still exceeds the target $O(d+\log k)$. Actual verifier failures require controlling the continuation.

## Boundary tests

The code checks all trace coefficients in named small fields, the cyclic rotation identity, degree by a binary Möbius transform, each input's exact mask failure frequency, the cumulative first-success logic, and the anchor interpolation against direct products of roots. The repeated-mask case fails to amplify, and dropping P destroys the removable values already on the source. The binary trace of 1 vanishes in even dimension, so using a fixed trace coefficient as if it were independent uniform randomness is unsound. The saved results state the finite field sizes and which coefficient tuples were exhausted. The small chain uses all padded source types with one slack bit as an arithmetic control; it does not instantiate the fixed compiler rates.

The reciprocal and flat guarantees apply pointwise before fixing a draw. They do not imply simultaneously correct answers at all addresses for a single draw. They can be charged to multiple read occurrences by linearity of expectation, provided all the other necessary rows have a corresponding construction. Recursively evaluating the root approximant at a child address does not generally produce the honest rectangle value.
