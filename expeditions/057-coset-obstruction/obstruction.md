# Few multiplicative cosets force high degree

**Claim status — proved by the elementary argument below, novelty unknown.** The Boolean zero flag already obstructs the proposed small-coset route. If a reciprocal and its zero flag have degree at most $D$, and their allowed nonzero error sites form $t$ multiplicative cosets of total density at most $2^{-s}$, then

$$
\log_2 t\ \ge\ s\left(\left\lfloor\frac{k-1}{D}\right\rfloor-1\right)
\qquad (D>0). \tag{1}
$$

At $D\le C\sqrt{k}$ and $s=\lfloor\sqrt{k}\rfloor$, this requires
$t\ge 2^{k/C-O_C(\sqrt{k})}$. In particular, polynomially many cosets at this precision force $D\ge\lceil k/2\rceil$ for all sufficiently large $k$. The argument applies to every multiplicative subgroup, including subgroups with composite order or composite index. The coefficients of the reciprocal on its allowed error set may be arbitrary field elements.

The density in this statement is the size of the **complete coset cover**. This is the density charged by the reduced moment construction in [056](../056-reciprocal-density/two-cosets.md). The distinction becomes essential when a word has only a few actual mistakes inside a much larger cover.

## Exact statement and averaging

Let $F=\mathrm{GF}(2^k)$, $k\ge2$. Let $H\le F^*$ have odd order $L$ and quotient $G=F^*/H$ of order $M=(2^k-1)/L$. Let $T$ be the union of $t$ distinct $H$-cosets, where $1\le t\le M$. Suppose there is a Boolean function $P:F\to\mathrm{GF}(2)$ such that

$$
P(0)=1,\qquad \deg_2 P\le D<k,\qquad
P(x)=0\quad\text{for all }x\in F^*\setminus T.
$$

Every jointly correct inverse and zero flag outside $T$ supplies such a $P$. Average the flag by

$$
\overline P(x)=\sum_{h\in H}P(hx),
$$

with the sum in characteristic two. Multiplication by each fixed $h$ is binary linear. Therefore $\overline P$ has degree at most $D$, is $H$-invariant, and is still Boolean. Since $L$ is odd, $\overline P(0)=1$. Since $T$ is a union of whole cosets, $\overline P$ vanishes on $F^*\setminus T$.

Let $B\subseteq G$ be the support of $\overline P$ away from zero and write $b=|B|$. Then $b\le t$. The sum of a Boolean polynomial of degree less than $k$ over the whole $k$-cube is zero. Applying this to $\overline P$ gives $1+Lb=0$ in characteristic two. Thus $b$ is positive and odd.

If $D=0$, the pin forces $\overline P=1$, so $b=M$ and the cover has density one. The high-precision conclusions henceforth concern $D>0$ and $t<M$.

## Products force odd intersections

Fix an integer $r\ge1$ with $rD<k$, and choose any $a_1,\ldots,a_r\in F^*$. Repetitions are allowed. The Boolean product

$$
Q(x)=\prod_{j=1}^r\overline P(a_jx)
$$

has degree at most $rD<k$ and takes value one at zero. Each proper Boolean monomial has even cube sum, so $\sum_{x\in F}Q(x)=0$. It follows that $\sum_{x\ne0}Q(x)=1$. The product is constant on each $H$-coset, whose odd size contributes the same parity as one point. Hence

$$
\left|\bigcap_{j=1}^r a_j^{-1}B\right|
\quad\text{is odd and positive}. \tag{2}
$$

This deduction uses only the pin, the degree cap, and the multiplicative coset structure. It uses no bound on the number of moment rows and no assumption about their linear independence.

## Counting the intersections

Normalize the first translate to be $B$. Sum the intersection sizes over all ordered choices of the remaining $r-1$ quotient elements. For each $x\in B$, there are exactly $b$ choices of a multiplier $a$ with $ax\in B$. The sum is therefore $b^r$. There are $M^{r-1}$ choices, each with a positive intersection by (2), giving

$$
b^r\ge M^{r-1}. \tag{3}
$$

The all-identity choice has intersection size $b$, giving the slight strengthening

$$
b^r-b+1\ge M^{r-1}. \tag{4}
$$

Since $b\le t$, (3) yields

$$
t\ge (M/t)^{r-1}. \tag{5}
$$

For $r\ge2$ and $t<M$, (4) makes this inequality strict. Indeed $t^r-t+1\ge M^{r-1}$, while $t^r\ge M^{r-1}$ would be an equality only when $t=1$, which is incompatible with $M>t$ and (4).

Counting distinct translates gives an additional finite bound. For $1\le r\le M$ with $rD<k$, every set of $r$ labeled translates has a common point. Each quotient point lies in exactly $b$ of the $M$ translates. Consequently

$$
M\binom{b}{r}\ge\binom{M}{r}. \tag{6}
$$

Equal translates caused by a stabilizer remain separately labeled, so this count also covers periodic supports. For $r=2$, (6) is exactly

$$
b(b-1)\ge M-1.
$$

Because $b$ is odd, one may substitute the largest odd integer at most $t$ in the left side. In particular, one or two available cosets in a proper cover require $D\ge\lceil k/2\rceil$. The argument covers proper covers with more cosets as well.

## Precision and the square-root target

Write $\eta=t/M$ for the full cover density. If $\eta\le2^{-s}$ with $s>0$, (5) gives $t\ge2^{s(r-1)}$ whenever $rD<k$. Choosing $r=\lfloor(k-1)/D\rfloor$ proves (1). The strict inequality noted above applies whenever this $r$ is at least two.

A useful integer form is that, for any $r\ge2$,

$$
t\le2^{s(r-1)}\quad\Longrightarrow\quad D\ge\left\lceil\frac{k}{r}\right\rceil. \tag{7}
$$

To prove (7), assume $rD<k$. Then $M^{r-1}\ge(2^st)^{r-1}\ge t^r$, contradicting (4), including the case $t=1$. In particular $t\le2^s$ forces the half-degree lower bound. For a fixed constant $A$, $t\le k^A$ and $s=\lfloor\sqrt{k}\rfloor$ satisfy this inequality eventually.

For a fixed $C>0$, if $D\le C\sqrt{k}$ and $s=\lfloor\sqrt{k}\rfloor$, then

$$
\left\lfloor\frac{k-1}{D}\right\rfloor
\ge\frac{\sqrt{k}}{C}-O_C(1),
\qquad
\log_2t\ge\frac{k}{C}-O_C(\sqrt{k}).
$$

Thus allowing exponentially many cosets is necessary at the proposed degree and precision scales. For example $k=4096$, $D=128$, and $s=64$ allow $r=31$, so any such proper cover has more than $2^{1920}$ cosets. This is a restriction on the proposed structured support family. It leaves the degree of general approximate reciprocals unresolved.

## An inverse alone costs one extra flag degree

Let $U:F\to F$ have degree at most $d$ and agree with $x^{-1}$ at every nonzero input outside $T$. Choose a binary linear functional $\lambda:F\to\mathrm{GF}(2)$ with $\lambda(1)=1$ and set

$$
P(x)=\lambda(1+xU(x)).
$$

Then $P(0)=1$, $P(x)=0$ at each correct nonzero input, and $\deg_2P\le d+1$. Applying the theorem with $D=d+1$ gives all the same bounds with that substitution. In particular polynomially many cosets at square-root precision require

$$
d\ge\lceil k/2\rceil-1.
$$

The exponential-coset lower bound at $d\le C\sqrt{k}$ retains the exponent $k/C-O_C(\sqrt{k})$. Arbitrary wrong field values therefore do not bypass this obstruction. The pinned convention $U(0)=0$ is compatible with the construction, and the flag identity at zero holds for every value of $U(0)$.

## Random draws and the cover budget

The result applies separately to each drawn polynomial. A common subgroup across draws is unnecessary. Suppose each draw has at most $t_0$ cosets in an allowed cover and satisfies the same flag degree cap. For any $r\ge2$ with $rD<k$, every draw has cover density at least $t_0^{-1/(r-1)}$ by (5). The same lower bound therefore holds for the expected cover density.

For an $H$-equivariant inverse and an $H$-invariant flag, the actual joint error set is a union of whole $H$-cosets. In this case the cover may be the actual error set. Averaging a pointwise error guarantee over the nonzero inputs then supplies the expected-density hypothesis.

For an arbitrary nonsymmetric word, the hypothesis must explicitly bound the expected size of its complete coset cover. An average bound on its actual mistakes alone does not provide that cover bound. In GF(64), the degree-one flag $1+\operatorname{Tr}(x)$ is one at 31 nonzero points. Averaging it over the order-nine subgroup gives the constant-one flag, with 63 nonzero support points. Its original support meets all seven cosets. Both descriptions correctly assign density one to the complete coset cover.

## Adversarial controls and known bounds

The pin and the strict inequality $rD<k$ are indispensable. Dropping the pin admits the zero flag. At the boundary $k=4$, $D=2$, the flag of $\{0\}\cup H$ for an order-five subgroup has just one nonzero support coset, and two different quotient translates are disjoint.

The pair count can attain equality in infinitely many field dimensions. If $3\mid k$, let $L=(2^k-1)/7$ and use

$$
P(x)=1+\operatorname{Tr}_{8/2}(x^L).
$$

This has degree $k/3$, and its quotient support has size three in the order-seven quotient. Every pair of distinct translates intersects in exactly one point, attaining $b^2-b+1=M$. Some triples are disjoint, with $3\deg P=k$. The checker realizes this family at $k=3,6,9$. These are flag controls. A full reciprocal has its additional moment constraints.

The inequality $b^2-b+1\ge M$ has classical coding-theoretic precedent. Tang and Ding state the square-root bound for the minimum odd weight of a binary duadic code, with this sharper form under the multiplier $-1$. Their Theorem 1 attributes it to Huffman and Pless, Theorem 6.5.2. Here the low-degree product gives the required odd-intersection condition directly. The reciprocal-cover interpretation and higher-fold counting are recorded with novelty unknown. [Tang and Ding, Theorem 1, printed p. 7843, DOI 10.1109/TIT.2022.3193715](https://www.cse.ust.hk/faculty/cding/JOURNALS/it226.pdf#page=2)

[The checker](check_obstruction.py) exhausts every pinned invariant Boolean truth table for $2\le k\le10$ and every odd quotient order $3\le M\le15$ dividing $2^k-1$. It computes the degree directly in additive coordinates and independently checks the reduced flag moments. There are 68,584 tables. For all 65 tables below half degree, it checks the applicable distinct-translate intersections, including 17,241 nonconstant product choices. The boundary and density controls above are separate. Ordinary and optimized Python runs give identical [results](obstruction-results.json).
