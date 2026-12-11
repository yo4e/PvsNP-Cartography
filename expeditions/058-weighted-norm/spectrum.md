# Weighted norm spectra and the first degree barrier

A binary projection need not preserve the lifted reciprocal degree and can increase it by exactly $b-1$. Arbitrary field-valued seeds therefore require a separate analysis. Two exact conclusions survive that freedom. On any prescribed codimension-$s$ linear failure subspace, erasure already has the minimum possible reciprocal degree. For unrestricted seed failure sets at precision $2^{-s}$, the same construction is globally optimal for the joint inverse-and-flag problem whenever $a\ge b-s-1$.

These are written internal deductions with novelty unknown. The bounded computation checks their formulas independently in additive truth tables.

## Exact spectrum, including the origin

Let $F=\mathrm{GF}(2^k)$ and $E=\mathrm{GF}(2^b)\subset F$, with $k=ab$ and $a,b\ge2$. Write $q=2^b$ and

$$
\nu=\frac{2^k-1}{q-1},\qquad N(x)=x^\nu.
$$

Let $G:E\to F$ satisfy $G(0)=0$. Its unique canonical polynomial over $F$ is

$$
G(Y)=\sum_{e=1}^{q-1}c_eY^e.
$$

Interpolation over the $q$ distinct elements of $E$ gives this representation even when the coefficients lie outside $E$. Define $U(0)=0$ and $U(x)=G(N(x))/x$ for $x\ne0$. Then

$$
U(X)=\sum_{e=1}^{q-1}c_eX^{\nu e-1}. \tag{1}
$$

All these exponents lie between $1$ and $2^k-2$. Distinct seed exponents remain distinct. The binary expansion of $\nu e$ consists of $a$ copies of the $b$-bit expansion of $e$. Writing $w(e)$ for its weight and $z(e)=v_2(e)$ for its trailing-zero count gives the exact formula

$$
\deg_2U=C_a(G):=\max_{c_e\ne0}\{a\,w(e)+z(e)-1\}. \tag{2}
$$

The zero seed gives $U=0$ separately. The maximum formula concerns nonzero $G$. The identity relating binary degree to canonical exponent weight is the one used in the [057 norm calculation](../057-coset-obstruction/construction.md).

There is a useful compatible Boolean zero flag for every seed. For the zero seed use the constant flag one. For nonzero $G$, choose a binary linear functional $\lambda:F\to\mathrm{GF}(2)$ with $\lambda(1)=1$ and put

$$
P(x)=\lambda(1+G(N(x))).
$$

It satisfies $P(0)=1$ and vanishes wherever the nonzero reciprocal is correct. If $d=\max_{c_e\ne0}w(e)$, then

$$
\deg_2P\le ad\le C_a(G)+1. \tag{3}
$$

Consequently the joint nonzero failures are exactly the norm fibers over $\{y\in E^*:G(y)\ne1\}$. Their density is the cardinality of this seed failure set divided by $q-1$.

For the identity extension $a=1$, the coefficient $c_1$ requires an origin correction. The canonical pinned lift is

$$
U(X)=c_1X^{q-1}+\sum_{e=2}^{q-1}c_eX^{e-1}.
$$

Thus $c_1\ne0$ forces degree $b$. Formula (2) applies to $e\ge2$ in this boundary case. In particular $G(Y)=Y$ has pinned lift degree $b$ when $a=1$.

## Every complete norm cover admits averaging

The lower bounds also apply to an arbitrary original reciprocal word, before it is put in norm form. Let $H=\ker N$ and let $T=N^{-1}(S)$ for a seed cover $S\subseteq E^*$. Suppose $V(0)=0$ and $V(x)=x^{-1}$ outside $T$ on $F^*$. Set

$$
\overline V(x)=\sum_{h\in H}hV(hx).
$$

Each summand has degree at most $\deg_2V$, because its input and output multipliers are binary linear. The pin remains zero. If $x\notin T$, every summand equals $x^{-1}$, and the odd order of $H$ makes their sum $x^{-1}$. Changing variables in the sum gives

$$
\overline V(hx)=h^{-1}\overline V(x)\quad(h\in H).
$$

Therefore $x\overline V(x)$ is constant on norm fibers. It equals $G(N(x))$ for a uniquely defined $G:E\to F$ with $G(0)=0$. This recovers (1) with degree at most the original degree. A Boolean flag can be averaged with no output multiplier, as used below. Thus every degree lower bound under a complete norm-cover budget applies to arbitrary original words satisfying that budget.

Averaging preserves correctness outside the cover and can enlarge the actual error set within it. The checker starts with the exact GF(16) inverse changed only at input $1$. Averaging over the order-five norm kernel erases the entire five-element coset, while reducing degree from four to two. Both words have the same charged one-coset cover.

## What projection preserves

An **$E$-linear** map $\pi:F\to E$ with $\pi(1)=1$ preserves every feasible charged error cover and cannot increase (2). Indeed

$$
\pi(G(y))=\sum_e\pi(c_e)y^e,
$$

so its spectral positions form a subset of the original positions. Every old success $G(y)=1$ remains a success. Such a map exists by extending $1$ to an $E$-basis of $F$. One can also use $\pi(z)=\operatorname{Tr}_{F/E}(\eta z)$ with $\operatorname{Tr}_{F/E}(\eta)=1$. A previously supplied flag remains correct outside the old cover. Thus optimizing over coefficients in $F$ gives the same optimum as optimizing over coefficients in $E$ for any fixed cover and degree caps.

A **binary-linear** projection to $\mathrm{GF}(2)$ preserves the ordinary Boolean seed degree but can increase (2). Take $G(Y)=Y$. Its lift has degree $a-1$. For every $\lambda$ fixing $1$, its restriction to $E$ is a nonzero linear functional, hence has the form $\operatorname{Tr}_{E/2}(\beta Y)$ with $\beta\ne0$. All exponents $1,2,4,\ldots,2^{b-1}$ occur in that trace. The projected seed's lift therefore has degree $a+b-2$.

More generally, projection can fill cyclic rotations of the original exponent support. Every rotation has the same weight, while its trailing-zero count can increase. This gives the sharp universal additive estimate

$$
C_a(\lambda\circ G)\le C_a(G)+b-1
$$

whenever the projected seed is nonzero. The monomial example attains equality. The low-degree flag in (3) applies the projection to $G\circ N$ before any division, so it retains its stated bound.

## A precision lower bound for every weighted seed

Suppose $1\le s<b$ and

$$
\#\{y\in E^*:G(y)\ne1\}\le(q-1)2^{-s}.
$$

Since the left side is an integer, it is at most $2^{b-s}-1$. The nonzero polynomial $1+G(Y)$ takes value one at zero and has at least $q-2^{b-s}$ roots. Its leading exponent $e$ must therefore satisfy $e\ge q-2^{b-s}$, so its first $s$ binary digits are one.

If $w(e)=s$, the exponent is exactly $2^{b-s}(2^s-1)$ and has cost $as+b-s-1$. If $w(e)\ge s+1$, its cost is at least $a(s+1)-1$. Hence every such seed obeys

$$
\boxed{\deg_2U\ge as+\min(a,b-s)-1.} \tag{4}
$$

The argument uses the root bound over $F$, so coefficients outside $E$ are covered directly. The [057 erasure construction](../057-coset-obstruction/construction.md) has degree

$$
D_{\rm flat}=as+b-s-1=(a-1)s+b-1. \tag{5}
$$

It follows that (5) is the exact global minimum reciprocal degree in the weighted norm family whenever $a\ge b-s$. If $a<b-s$, an improvement on (5) must use seed Boolean degree at least $s+1$ and must pay at least $a(s+1)-1$.

## Exact optimality on every prescribed linear failure space

Let $W\le E$ be a binary linear subspace of codimension $s$, where $1\le s<b$. Assume only that $G=1$ on $E\setminus W$, together with $G(0)=0$. Values on $W\setminus\{0\}$ may be arbitrary elements of $F$, and some of them may equal one. Then

$$
\boxed{\deg_2U\ge(a-1)s+b-1.} \tag{6}
$$

For the proof put $R=1+G$, supported in $W$, and $m=b-s$. The subspace vanisher is a linearized polynomial

$$
L_W(Y)=\prod_{w\in W}(Y+w)
      =\sum_{j=0}^{m}\ell_jY^{2^j},\qquad \ell_0\ne0.
$$

Its form follows by adjoining one binary basis vector at a time and using
$L_{W+\langle u\rangle}=L_W^2+L_W(u)L_W$. Its nonzero linear coefficient is the product of the nonzero roots. Evaluate $L_W(Y)/Y$ as a polynomial, including its value $\ell_0$ at zero. Since $R(0)=1$,

$$
\sum_{y\in E}R(y)\frac{L_W(y)}{y}=\ell_0. \tag{7}
$$

The canonical coefficients of $G$ satisfy

$$
c_{q-2^j}=\sum_{y\in E}R(y)y^{2^j-1}
\quad(0\le j\le m), \tag{8}
$$

where $y^0=1$, including at zero. For $j\ge1$, this is multiplicative Fourier interpolation and the vanishing sum of a nontrivial power on $E^*$. For $j=0$, $c_{q-1}=\sum_{E^*}G=1+\sum_{E^*}R=\sum_E R$, using $R(0)=1$.

Equations (7) and (8) give

$$
\sum_{j=0}^{m}\ell_jc_{q-2^j}=\ell_0\ne0. \tag{9}
$$

At least one of these coefficients is nonzero. Its exponent has $b-j$ leading ones and $j$ trailing zeros, so its lifted cost is

$$
a(b-j)+j-1\ge a(b-m)+m-1=(a-1)s+b-1.
$$

This proves (6). Erasing precisely on $W\setminus\{0\}$ attains equality and supplies a flag of degree $as$. Arbitrary amplitudes on a fixed subspace cover therefore have the same optimum. More generally, any seed failure set contained in a proper binary subspace inherits the bound for that containing space.

## The flag gives one stronger global degree tier

Charge a full seed cover $S\subset E^*$ with $|S|/(q-1)\le2^{-s}$. Suppose the norm lift $U$ and a Boolean flag $P$ are both correct outside $N^{-1}(S)$, have their specified values at zero, and both have degree at most $J$. The flag may initially be noninvariant. Average it over $H=\ker N$ in characteristic two. The odd group order preserves the pin, and averaging preserves the degree cap and vanishing outside the complete cover. The averaged flag has the form $Q\circ N$ for a Boolean $Q:E\to\mathrm{GF}(2)$ with $Q(0)=1$. Canonical exponents give

$$
\deg_2(Q\circ N)=a\deg_2Q.
$$

If $J<a(s+1)$, then $\deg_2Q\le s$, while its support has at most $1+|S|\le2^{b-s}$ points. Minimum-weight rigidity of binary Reed–Muller words implies that this support is a codimension-$s$ affine flat. The pin makes it a linear subspace $W$. Its size exhausts the cover budget, so $S\cup\{0\}=W$. The fixed-space bound (6) applies to $U$.

Consequently every such joint pair satisfies

$$
\boxed{J\ge\min(as+b-s-1,\ a(s+1))
       =as+\min(a,b-s-1).} \tag{10}
$$

Together with (5), this determines the **exact global joint optimum** whenever

$$
a\ge b-s-1.
$$

The case $b-s=1$ gives $J=as$, as required. At the separate precision endpoint $s=b$, integrality forces zero nonzero-input errors. Then $U$ is the exact inverse of degree $k-1$, and its exact zero flag has degree $k$.

### An elementary equality-case argument

Here is the needed minimum-weight rigidity statement in the form used above. A nonzero Boolean polynomial $f$ in $b$ variables of degree at most $s<b$ has support at least $2^{b-s}$. Choose a monomial of maximum degree $d$. On every fiber obtained by fixing its other $b-d$ variables, the sum of the restriction is one, giving at least one support point in each of $2^{b-d}$ fibers.

Suppose equality $|\operatorname{supp}f|=2^{b-s}$ holds. For any affine hyperplane meeting the support on both sides, each restriction has at least $2^{b-s-1}$ support points, so both halves have that exact size. Translate one support point to zero and let $A$ be the binary span of the translated support. Every nonzero linear functional on $A$ is nonconstant on the support and hence is balanced there. Character orthogonality then makes the support indicator constant on $A$. Since it is nonempty, the support equals $A$ and has dimension $b-s$. Translating back gives the claimed affine flat. This is the standard equality structure, reconstructed here with the pin explicit.

## Distributions and remaining scope

All degree and support claims above are deterministic. A distribution with a common degree cap and expected full seed-cover density at most $2^{-s}$ contains a draw meeting that density bound. Therefore the same lower bounds apply. Conversely, uniform nonzero multiplicative scaling of a fixed word preserves its spectrum costs and gives its uniform-input density as the error probability at every fixed nonzero input. The exact optima in the stated parameter regions therefore also hold for this randomized norm-family problem.

The full-cover condition remains essential if a supplied flag is nonsymmetric. An arbitrary bound on its actual wrong addresses does not itself bound the norm-coset cover. Norm-invariant pairs have whole-coset actual error sets and satisfy the stated counting interpretation directly. The [057 averaging control](../057-coset-obstruction/obstruction.md) exhibits the distinction.

Outside $a\ge b-s-1$, the joint lower bound (10) leaves a gap below the erasure construction (5). The square-root-precision parameters $a=u$, $b=u^3$, $s=u^2$ lie in this remaining regime. The present argument excludes improving their prescribed linear failure subspaces by changing error amplitudes. An improvement using different, succinctly specified failure geometry remains open. Formula (2) describes the relevant spectral cost, while the binary-projection counterexample prevents collapsing this question to Boolean masks without an added degree charge.

## Bounded independent controls

[check_spectrum.py](check_spectrum.py) evaluates arbitrary $F$-coefficient seeds in embedded subfields, computes their lifts directly as truth tables, and compares the additive ANF degrees with (2). It also checks the polynomial representation at zero, the compatible flags, the $E$-linear projection, and the binary-projection counterexample. Fixed-space controls range over every proper nonzero subspace in the named seed dimensions, with arbitrary amplitudes including coefficients outside $E$, and verify (9) as well as the lower bound. A separate enumeration checks minimum-weight rigidity for every pinned Boolean flag through four seed bits. The root-threshold cost formula is checked over the displayed integer parameter range.

A weighted-averaging control also checks the passage from an arbitrary original word to norm form and the possible expansion of its actual errors. These computations are finite controls of the written proofs. The results contain the full parameter counts and field encodings. Ordinary and optimized Python runs agree. [spectrum-results.json](spectrum-results.json)
