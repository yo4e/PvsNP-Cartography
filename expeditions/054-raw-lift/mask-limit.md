# Least degree of a nonzero exact-or-zero reciprocal

Let $F=\mathrm{GF}(2^k)$, $k\ge2$, and put $I(0)=0$ and $I(x)=x^{-1}$ for
$x\ne0$. Range over nonzero words $u:F\to F$ with $u(0)=0$ and
$u(x)\in\{0,I(x)\}$ at every nonzero input. Equivalently $u=gI$ for the
nonzero Boolean mask $g(x)=xu(x)$ with $g(0)=0$. There is no required
size for the support of $g$, and no degree restriction on $g$ itself.

    min_u deg_2(u) = ceil(2 sqrt(k)) - 2.

## Lower bound for arbitrary Boolean masks

Set $N=2^k$. Every field word has one representative of ordinary degree
below N, and its vectorial Boolean degree is the largest binary weight
of an occurring exponent. This standard representation is described in
[Carlet, Proposition 6, p. 63](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=63).

Since $g^2=g$, its nonzero positive exponents are closed under cyclic
rotation of their k bits. Squaring rotates each exponent and squares its
coefficient, with no collision between different exponents. Here multiples
of $N-1$ reduce to the positive representative $N-1$. The constant term
is zero and at least one positive exponent occurs. For every occurring
exponent $2\le j\le N-1$, the coefficient at $j-1$ of $u$ is nonzero:
in $Xu$ only exponent N can wrap on reduction modulo $X^N-X$, and it
wraps to 1. Thus the argument does not need to divide a constant term
or change the stipulated value at zero.

Take an occurring exponent of weight $1\le w<k$. Among the w cyclic gaps
between its ones, the longest zero-run has length at least
$\lceil k/w\rceil-1$. Rotate that run into the low positions, obtaining
an occurring $j\ge2$. Subtracting one removes one set bit and fills all
the trailing zeros, giving

    deg_2(u) >= wt(j-1) >= w + ceil(k/w) - 2.

For $w=k$ the sole exponent is $N-1$, and the induced exponent $N-2$
has weight $k-1$, the same formula. In particular the fully open mask
on all nonzero inputs is covered.

## Attainment

The minimum of $w+\lceil k/w\rceil$ over $1\le w\le k$ is
$n=\lceil2\sqrt{k}\rceil$. Indeed it is the least integer sum of two
positive integers whose product is at least k; at a fixed sum n the
largest product is $\lfloor n^2/4\rfloor$. For $k\ge2$ an optimizer
$w\ge2$ exists, choosing the larger entry of a balanced pair if needed.

Choose a cyclic k-bit exponent e with w set bits and all spacings between
successive ones either $\lfloor k/w\rfloor$ or $\lceil k/w\rceil$.
Take $g(x)=\mathrm{Tr}(c x^e)$ with $c\in F$ of absolute trace one.
Then $g(0)=0$, $g(1)=1$, and the only exponents in its canonical
expression are rotations of e. Repeated rotations may cancel, but the
whole mask is nonzero. All occurring exponents are at least 3 because
$w\ge2$. Therefore ordinary exponent subtraction by one gives the
polynomial for $u=gI$ even at zero. Each of its exponents has weight
at most $w+\lceil k/w\rceil-2$. This attains the lower bound, including
the case $w=k$.

[Nawaz, Gong and Gupta, §4, Lemma 3 and Theorem 2](https://cacr.uwaterloo.ca/techreports/2006/cacr2006-09.pdf)
already use the rotated-weight estimate for regularly spaced exponents
to bound low-degree products of Boolean trace components of inversion.
Taking all coordinate traces underlies the same upper construction.
The orbit argument here gives the lower bound for the whole field-valued
word over *all* nonzero exact-or-zero masks in the stated model.
No priority claim is made. A scalar Boolean annihilator and a
field-valued word under this support restriction have different defining
conditions.

This degree cost applies to any nontrivial draw of the combined
first-success word as well as to a single mask. It sets no lower bound
depending on the required miss probability and does not rule out an
unrestricted approximant which sometimes returns a wrong nonzero field
element. The zero word would have smaller degree and never supplies a
correct reciprocal on a nonzero address. The executable exhausts all
eligible nonempty supports at k=2,3,4 and evaluates one named attaining
construction at each k=2 through 10.
