# Target density forces a run of high bits

Let $F=\mathrm{GF}(2^k)$, $k\ge2$, $N=2^k$, and $n=N-1$. A word $u:F\to F$ satisfies $u(0)=0$ and $u(x)\in\{0,x^{-1}\}$ for $x\ne0$. Count successes and misses on the **n nonzero inputs**. Write $D=\deg_2 u$ for the maximum Boolean degree on its field-output coordinates. Set $g(x)=xu(x)$, a Boolean-valued field word with $g(0)=0$. The problem places no additional degree or circuit constraint on this mask.

## A degree lower bound for a specified miss rate

For integer $1\le s\le k$, success on at least a $1-2^{-s}$ fraction of $F^*$ implies

$$
D\ \ge\ s-3+\left\lceil 2\sqrt{k-s+1}\right\rceil. \tag{1}
$$

Let $g(X)$ be the unique univariate representative of ordinary degree below $N$. The nonzero polynomial $1+g(X)$ has all successful inputs as roots and takes value one at zero. Thus $\deg_{\rm uni}g$ is at least their number, which is at least $\lceil n(1-2^{-s})\rceil=N-2^{k-s}$. The k-bit representation of the leading exponent $j$ must start with **s ones**. This is where the density enters.

Write $w$ for the binary weight of $j$. As in [054](../054-raw-lift/mask-limit.md), $g^2=g$ closes its occurring exponents under cyclic rotations of k bits. For every rotation $j'\ge2$, the univariate coefficient of $u$ at $j'-1$ is nonzero, because multiplication by $X$ can only wrap degree $N$ to exponent one. The Boolean degree of a field word is the largest binary weight of an occurring exponent. If a cyclic gap has $z>0$ zeros, rotate that gap into the low bits. Binary subtraction by one gives weight $w-1+z$ and hence $z\le D-w+1$. Zero gaps satisfy the same cap because $D\ge w-1$, also when $w=k$ by the exponent $N-2$ of $u$. This proof covers the possible rotation with exponent one without assuming that dividing a monomial by $X$ preserves its value at zero. [Carlet, Proposition 6, p. 63](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=63)

Among the $w$ cyclic spacings between ones, the $s-1$ internal gaps of the leading run contain no zeros. The remaining $w-s+1$ gaps hold all $k-w$ zeros. Therefore

$$
k-w\le(w-s+1)(D-w+1),\qquad
k-s+1\le(w-s+1)(D-w+2).
$$

The last two factors are positive integers with sum $D-s+3$. Their product is at most the square of half that sum, proving (1). Equivalently the integer sum must be at least $\lceil2\sqrt{k-s+1}\rceil$. At $s=1$ this recovers the minimum degree for any nonzero support from 054. At $s=k$, integrality forces the exact inverse, of degree $k-1$, as the formula gives.

For $s=\lfloor\sqrt{k}\rfloor$, (1) gives $D\ge 3\sqrt{k}-O(1)$. The 054 trace construction uses $O(k^{3/4})$ degree at this density. The estimates leave room for other one-sided approximants of order $\sqrt{k}$ with a larger constant. This is a lower bound for the approximation primitive; a shared verifier proof can choose other field words.

The same lower bound applies if a distribution on one-sided degree-$D$ words succeeds at **each** nonzero input with probability at least $1-2^{-s}$. Averaging supplies an individual draw meeting the density assumption. Conversely, given an individual $u$ of density $p$, a uniform $\lambda\in F^*$ gives the one-sided word $\lambda u(\lambda x)$ of the same degree and success probability $p$ at every nonzero $x$. Thus optimization over uniform-input density and over worst-input randomized success gives exactly the same optimum for this primitive. The recurrence does not require independent errors across inputs. Transferring between a denominator-zero flag and a field-output approximation still requires specifying both outputs.

## Exact density when the minimum degree fills a rectangle

Write $D_0=\lceil2\sqrt{k}\rceil-2$. Two infinite families allow a complete description of all masks at this degree. This calculation uses only cyclic rotations, the field trace, and the norm. It makes no priority claim about the related classical trace codes.

**Square dimensions.** Let $k=r^2$, $r\ge2$. Here $D_0=2r-2$. For any nonzero occurring exponent of weight $w$, all its spacings, counting the terminal one, are at most $D_0-w+2$. Their sum is $k$, hence

$$
r^2\le w(2r-w)=r^2-(w-r)^2.
$$

Thus $w=r$ and every spacing is $r$. There is exactly one allowed orbit, the $r$ rotations of $e=n/(2^r-1)$. Every Boolean mask on this orbit has the form
$g(x)=\operatorname{Tr}_{2^r/2}(c x^e)$ with $c\in\mathrm{GF}(2^r)$. In fact squaring the coefficient at $e$ gives the next coefficient, and period $r$ forces the first coefficient into the indicated subfield. The constant coefficient vanishes at zero. Conversely every such trace is allowed: the canonical exponents in the nonzero orbit have weight $r$ and the largest gap has $r-1$ zeros. Dividing positive exponents by $X$ gives $u$ of degree $D_0$ with the required zero value (all exponents exceed one). The zero trace coefficient gives the zero word separately.

For $c\ne0$ the norm $x\mapsto x^e$ is uniform on $\mathrm{GF}(2^r)^*$ as $x$ ranges through $F^*$. Exactly $2^{r-1}$ of those $2^r-1$ nonzero field elements have trace one against $c$. Every nonzero degree-$D_0$ word therefore has the **same** conditional success probability

$$
p_r=\frac{2^{r-1}}{2^r-1}. \tag{2}
$$

**Adjacent side lengths.** Let $k=r(r+1)$, $r\ge2$. Then $D_0=2r-1$, and $w(2r+1-w)\ge r(r+1)$ holds only for $w=r,r+1$. Equality forces every spacing to be constant within each orbit. There are exactly two allowed orbits with respective periods $r$ and $r+1$. The same coefficient argument shows that every mask is the XOR of one trace of the norm into $\mathrm{GF}(2^r)$ and one trace of the norm into $\mathrm{GF}(2^{r+1})$, allowing zero coefficients. Every such nonzero combination attains $D_0$ by the two rotation bounds; the orbits are disjoint, so coefficients from the two cannot cancel.

For a uniform nonzero input the pair of norm values is independent and uniform in the two multiplicative subfields. Indeed their sizes $a=2^r-1$ and $b=2^{r+1}-1$ are coprime. Writing the input as a power of a field generator, the two norm coordinates depend on its index modulo $a$ and $b$, and $ab$ divides $n$. The four choices of zero/nonzero trace coefficients therefore yield success probabilities

| Nonzero trace coefficients | Fraction of nonzero inputs on which $u=I$ | Number of masks |
|---|---:|---:|
| Neither | $0$ | $1$ |
| Degree-$r$ subfield alone | $p_r$ | $a$ |
| Degree-$(r+1)$ subfield alone | $p_{r+1}$ | $b$ |
| Both | $(1-1/(ab))/2$ | $ab$ |

The last entry follows by multiplying the signed biases $1-2p_r=-1/a$ and $1-2p_{r+1}=-1/b$ of the independent bits. Thus the best possible density at the minimum degree is exactly $p_r$ in both families, tending to one half from above. This does not assert that general dimensions or larger degrees have the same distribution.

## Finite checks and attacks

[check_lower.py](check_lower.py) computes Boolean degrees directly by a Möbius transform for every eligible word through $k=4$, tests the leading-run implication against cyclic exponents, and reconstructs the predicted weight spectra in four finite fields by generating trace masks and counting their actual supports. The analytic conclusions above rely on the written deductions. Using ordinary degree of $u$ in place of Boolean degree, counting $0$ as a tested reciprocal, or selecting an arbitrary nonzero mask as evidence of high density changes the problem.
