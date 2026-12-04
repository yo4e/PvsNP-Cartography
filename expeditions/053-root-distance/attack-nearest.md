# How many nearest witnesses can low-degree roots reach?

## Construction and exact count

Use the [052 derivative chain](../052-noncanonical-repair/constructive.md)
with active rows indexed by $0,\ldots,m$, for $m\ge 2$. Its equations are
`f_0=1` and `D_i f_i=f_(i-1)`. Here `D_i` is binary difference along
the ith alpha coordinate. A satisfying assignment is specified on the
active types by one odd-parity final row: all earlier rows follow by taking
the indicated differences. There are `J=2^b` types, with
`b=ceil(log2(4m+1))`. Padding is free and remains in the metric.

Fix `0<=t<=m-2`. Write `u(alpha)=alpha_1 ... alpha_t`, with empty
product one. A single low-degree candidate $q_t$ has the following rows:

* At each `0<=i<=t`, keep the product of the first $i$ alpha bits.
* At row $m$, set $q_m=\alpha_m u(\alpha)$.
* Put zero at every remaining type, including padding.

The global degree is exactly `t+b+1`. Type multiplexing adds at most
$b$. The coefficient of the monomial `alpha_1 ... alpha_t alpha_m`
is the type indicator for $m$, of degree $b$.

Partition the alpha cube into pairs differing only at coordinate $m$,
ordered by its bit 0 then 1. Let $R$ be the pairs on which $u=1$,
and $B=|R|=2^{m-t-1}$. On these pairs $q_m=(0,1)$, and elsewhere
$q_m=(0,0)$.

For every satisfying $w$, let $a$ and $c$ be the counts of pairs
of odd final-row parity inside and outside $R$, respectively. The sum
$a+c$ is odd. In the preceding row $f_{m-1}$, each odd pair contributes
two disagreements, as its derivative equals one at both endpoints and
the candidate row is zero. On the final row every even pair in $R$
and every odd pair outside $R$ costs at least one disagreement. Together
the last two rows cost at least

    2(a+c) + (B-a) + c = B+a+3c >= B+1.

The other discarded active rows, `t+1<=i<=m-2`, contribute at least
`sum_i 2^(m-i) = 2^(m-t)-4` disagreements. Indeed $f_0=1$ and
`wt(D_i f_i)<=2 wt(f_i)` for absolute weight. The sum is zero when
`t=m-2`. All distances add over disjoint variable types.

Equality requires a single odd pair in $R$, matching $(0,1)$
there, any equal bits on every other pair in $R$, and zero everywhere
outside $R$ on $f_m$. These choices all attain equality: if the odd
pair has prefix $v\in\mathbb F_2^{m-1}$, then for $i<m$ the derived
row is exactly the indicator `alpha_[1..i]=v_[1..i]`. Differences in
coordinate $m$ remove all toggled equal pairs, and each successive
difference removes one more prefix coordinate. Since the first $t$
bits of $v$ are one, these rows agree exactly on `i<=t` and attain
all the subsequent lower weights. At every free padding type the unique
minimizer uses zero. Thus the full set of **nearest** satisfying witnesses
to this one candidate has size and relative distance

    L = B 2^(B-1),
    dist(q_t,SAT) = (3B-3)/(J 2^m).

The distance concerns this specified candidate. It upper-bounds the
minimum over all degree-`t+b+1` candidates.

## A counting obstruction for prescribed witnesses

Let the field have size `N=2^k`, with `k=m+b+s0` at fixed field slack
`s0`, and let the ordinary root cutoff be $K_A\le N$. Write
`rho=(N-K_A+1)/N` for the RS relative-distance bound, and put

    M_D = sum_(j=0)^D binom(k,j),     0 <= D <= k.

A field-valued word of vectorial Boolean degree at most $D$ has
$kM_D$ independent binary ANF coefficients. Each such word is at
relative symbol distance **strictly less** than `rho/2` from at most
one admissible codeword, by the triangle inequality. Each codeword
restricts to just one source assignment. In particular the number of
distinct nearest $w$'s admitting **any** admissible $A$ with
`A|H0=w` and any degree-$D$ word within that open radius is at most
$2^{kM_D}$. This bound permits arbitrary off-source extensions, arbitrary
non-codeword roots, and different roots for different $w$'s. It does
not select one preferred interpolation. The proportion of accessible
nearest witnesses is at most

    min(1, 2^(k M_D - (B-1+log2 B))).

In the actual compiler, any proof with `V/N < min(tau,rho/(2 kappa_A))`
decodes by the [050 rounding argument](../050-uniform-recursive-degree/full-degree-bridge.md)
to the unique nearby A codeword and its satisfying restriction. The same
count therefore upper-bounds the number of these prescribed nearest
witnesses reachable by low-failure degree-$D$ shared proofs. Distinct
continuations of one A row do not change that unique restriction.

For `log k=o(t)`, `t=o(k)`, fix any constant $\eta>0$. If

    D <= k/2 - (1+eta) sqrt(k t ln(2)/2),

then `M_D <= 2^k 2^(-(1+eta)^2 t)`. For completeness, if $X$ is
binomial $(k,1/2)$, its centered negative-exponential moment is
`cosh(lambda/2)^k <= exp(k lambda^2/8)`; Markov's inequality and
`lambda=4(k/2-D)/k` give this tail bound. Hence

    k M_D / B <= k 2^(b+s0+1) 2^(-((1+eta)^2-1)t) = o(1).

The accessible proportion is at most `2^(-(1-o(1))B)`. In particular
at `t=floor(sqrt(m))` this excludes witness-prescribed low-failure
lifting for virtually all closest witnesses, for every `D=O(t+log k)`.
The same conclusion holds at every fixed `D<=(1/2-c)k`, $c>0$, in
the displayed asymptotic regime.

## Attack on the quantifier

Issue #40 minimizes over all shared tuples, so a construction may use
one accessible solution selected for its algebraic structure. It may
even decode to a solution outside this set of nearest witnesses. Counting
can exclude almost all prescribed destinations while leaving the
existential minimization unconstrained. The result also leaves open
whether any accessible A row has a legal low-failure continuation.
The source uses the structured fixed-XOR template. A claim about the
image of a particular machine reduction needs a separate realization
argument.

The [finite check](attack_check_nearest.py) exhausts all active solutions
at $m=2,3,4$, verifies the complete nearest-witness sets, checks global
candidate degrees, and evaluates selected larger entropy comparisons
using integers. The finite capacity examples test only the decoding count at a
chosen field dimension. They do not instantiate source compiler margins or
execute the recursive verifier. The asymptotic statements use the fixed
050 slack and rely on the deductions above.
