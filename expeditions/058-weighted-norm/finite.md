# Exact small weighted-norm comparisons

**Status:** exact finite optima in the stated model; a separate, explicitly
bounded negative search at five seed bits; novelty unknown.

Allowing arbitrary wrong field values can improve a norm lift at a fixed
degree. The complete small census has six strict improvements over Boolean
erasure seeds. All six occur at degree caps where the only admissible Boolean
erasure seed is zero. After a nonzero Boolean erasure seed becomes available,
the two joint optima agree throughout the 39 tested parameter cases. That last
observation is finite evidence, not a general equality theorem.

The first unresolved high-precision tier suggested by the
[joint lower bound](spectrum.md) is $b=5,a=2,D=4$. A bounded search there rules
out every quadratic seed flag whose own support contains all inverse errors
and has at most 16 points including zero. It does not rule out adding inverse
errors outside a smaller flag support.

## The exact finite optimization problem

Let $E=\mathrm{GF}(2^b)$, $F=\mathrm{GF}(2^{ab})$, $a,b\ge2$, and

$$
q=2^b,\qquad M=q-1,\qquad
n=\frac{2^{ab}-1}{2^b-1},\qquad N(x)=x^n.
$$

The inverse seed $G:E\to E$ has $G(0)=0$. The independent Boolean flag seed
$Q:E\to\mathrm{GF}(2)$ has $Q(0)=1$. Their lifts are

$$
U(0)=0,\quad U(x)=G(N(x))/x\ (x\ne0),\qquad P(x)=Q(N(x)).
$$

The common degree cap applies to every binary coordinate of $U$ and to $P$.
An inverse miss is a nonzero seed point $y$ with $G(y)\ne1$. A joint miss has
$G(y)\ne1$ or $Q(y)\ne0$. Every such point represents exactly $n$ nonzero
addresses in $F$. Thus $t$ missed fibers means nonzero-input error density
$t/(q-1)$ and all-input error density $nt/2^{ab}$; the origin is correct.

The erasure comparison imposes $G\in\{0,1\}$ and $Q=1+G$. The unrestricted
comparison permits all field values of $G$ and chooses $Q$ independently.
By the $E$-linear retraction in [spectrum.md](spectrum.md), allowing
coefficients in the ambient field $F$ cannot improve either optimum. It is
therefore exact to solve over $E$.

These are optima for norm-invariant pairs, or equivalently for prescribed
whole-fiber error covers. Averaging over the odd norm kernel also handles a
flag initially presented without invariance when its errors are charged by
such a cover. The census does not optimize a noninvariant flag's individual
wrong addresses inside partly correct fibers.

## Two independent feasibility systems

Write the canonical seed polynomial as

$$
G(Y)=\sum_{e=1}^{M}c_eY^e,
\qquad C_a(e)=a\,\mathrm{wt}_b(e)+\nu_2(e)-1.
$$

The allowed exponents at degree $D$ are
$A_D=\{e:C_a(e)\le D\}$. This is an exact coefficient restriction from
[the weighted spectrum theorem](spectrum.md). It does not impose cyclic
rotation closure on a field-valued seed.

Fix a possible failure cover $T\subset E^*$. Put
$d_y=1+G(y)$ on $T$ and $d_y=0$ outside $T$. Multiplicative Fourier
interpolation gives, for each forbidden exponent,

$$
\sum_{y\in T}d_y y^{-e}=\mathbf 1_{e=M},
\qquad e\notin A_D. \tag{1}
$$

This linear system over $E$ is necessary and sufficient for a permitted
inverse seed correct outside $T$. Its unknowns may vanish, so $T$ is a cover
until the actual certificate is replayed. At the exact-inverse endpoint
$D=ab-1$, every positive seed exponent is allowed and (1) has no rows.

The flag must have seed degree at most $r=\lfloor D/a\rfloor$. The binary
Reed--Muller parity checks for a word supported on $T\cup\{0\}$ are

$$
\sum_{y\in T} Q(y)y^J=0^J,
\qquad |J|\le b-r-1, \tag{2}
$$

where $y^J$ is a product of public binary coordinates, and $0^\varnothing=1$.
This is a separate binary linear system. Using the inverse system alone would
give incorrect joint optima at several caps in the table below.

The search increases $|T|$ and exhausts every smaller cover level. Scalar
input multiplication preserves the coefficient cap and the flag degree, so
every nonempty cover can be normalized to contain the field element $1$.
At size $t$, the complete normalized level contains
$\binom{M-1}{t-1}$ covers. The optimal level may stop at its first witness;
the JSON says whether each level was complete. This early stop does not
weaken optimality, because all smaller levels have already been rejected.
After the inverse optimum has been found, an infeasible flag can reject a
later cover without another field solve.

The Boolean comparison enumerates every allowed Frobenius orbit. An orbit
must satisfy both $\max C_a(e)\le D$ and $a\,\mathrm{wt}(e)\le D$. Its trace
basis supplies all binary choices, which are enumerated by Gray code. This
is an exhaustive erasure comparison, not a sample of familiar trace masks.

## The 39 exact parameter cases

Each sequence is indexed by $D=1,\ldots,ab-1$ from left to right. All entries
are numbers of missed **nonzero norm fibers**, out of $2^b-1$.

| $b$ | $a$ | Degree caps | Inverse alone | Joint inverse and flag | Boolean erasure pair |
|---:|---:|---|---|---|---|
| 2 | 2 | 1–3 | 2, 1, 0 | 3, 1, 1 | 3, 1, 1 |
| 2 | 3 | 1–5 | 3, 2, 1, 1, 0 | 3, 3, 1, 1, 1 | 3, 3, 1, 1, 1 |
| 3 | 2 | 1–5 | 6, 5, 2, 1, 0 | 7, 5, 3, 1, 1 | 7, 7, 3, 1, 1 |
| 3 | 3 | 1–8 | 7, 6, 5, 3, 2, 1, 1, 0 | 7, 7, 5, 3, 3, 1, 1, 1 | 7, 7, 7, 3, 3, 1, 1, 1 |
| 4 | 2 | 1–7 | 14, 13, 8, 5, 2, 1, 0 | 15, 13, 10, 5, 3, 1, 1 | 15, 15, 15, 5, 3, 1, 1 |
| 4 | 3 | 1–11 | 15, 14, 13, 11, 6, 5, 3, 2, 1, 1, 0 | 15, 15, 13, 11, 7, 5, 3, 3, 1, 1, 1 | 15, 15, 15, 15, 7, 5, 3, 3, 1, 1, 1 |

The six strict joint gains occur at
$(b,a,D)=(3,2,2),(3,3,3),(4,2,2),(4,2,3),(4,3,3),(4,3,4)$.
They do not achieve error $1/2$ or better. The first admissible nonzero
Boolean erasure degree is $a+b-2$ in these small cases. No universal formula
for that first degree is inferred from the census.

The distinction between inverse and joint optima persists at high accuracy.
For example, $(b,a,D)=(4,2,5)$ needs two inverse miss fibers, but a joint pair
needs three. At $D=ab-1$, the inverse is exact while the joint optimum still
misses one fiber. The exact zero flag needs degree $ab$.

### A small strict-gain certificate

Use $E=\mathrm{GF}(8)$ with modulus $z^3+z+1$ and integer labels for the
polynomial basis. At $a=2,D=2$, take

$$
G(Y)=7Y+7Y^2,\qquad Q(y)=1+y_2,
$$

where $y_2$ is the high binary coordinate of $y$. Their truth tables, in
integer-label order $0,\ldots,7$, are

$$
G=(0,0,4,4,5,5,1,1),\qquad
Q=(1,1,1,1,0,0,0,0).
$$

The pair succeeds on the two nonzero fibers $y=6,7$, misses five, and both
lifted degrees equal two. The norm fiber size in $\mathrm{GF}(64)$ is nine,
so the actual joint error count is 45 of the 64 addresses. The only Boolean
erasure seed at this cap is zero, missing all seven nonzero fibers. The suite
also exhausts all 64 coefficient choices for $c_1Y+c_2Y^2$ and all eight
pinned affine flags, independently confirming the optimum of five.

### The nonlinear four-bit certificate

At $b=4,a=2,D=3$, the joint optimum is ten miss fibers out of fifteen,
whereas every Boolean erasure seed is zero. In
$\mathrm{GF}(16)=\mathrm{GF}(2)[z]/(z^4+z+1)$, one certificate is

$$
G(Y)=7Y+8Y^2+11Y^3+8Y^4+9Y^5+7Y^9,
\qquad Q(y)=1+y_3.
$$

The joint successful labels are $11,12,13,14,15$. The field-valued seed has
ordinary Boolean degree two, its reciprocal lift has degree three, and the
flag lift has degree two. Direct evaluation in $\mathrm{GF}(256)$ gives
170 joint errors, since each norm fiber has 17 elements. This certificate
has nine inverse miss fibers; the separate inverse-only optimum of eight
uses a different seed and cannot be paired with a degree-three flag at that
error budget. All tables and coefficients are retained in the JSON.

## Every small prescribed subspace allows no amplitude gain

For every proper nonzero binary linear subspace $W\le E$ in the displayed
ranges, the suite lets the values on $W\setminus\{0\}$ vary arbitrarily.
It tests inverse infeasibility at

$$
D=(a-1)s+b-2,
$$

and feasibility at $D+1$, where $s=\operatorname{codim}W$. At the endpoint,
the Boolean seed $1_{E\setminus W}$ attains the exact cost and has a compatible
flag. The tested orientations are:

| Seed bits $b$ | Extension factors $a$ | Spaces per $a$, by codimension |
|---:|---|---|
| 2 | 2, 3 | 3 |
| 3 | 2, 3 | 7, 7 |
| 4 | 2, 3 | 15, 35, 15 |
| 5 | 2 | 31, 155, 155, 31 |

This gives 536 subspace checks. Every one agrees with the
[fixed-subspace proof](spectrum.md). The finite controls alone do not establish
that theorem; the vanisher identity supplies the general argument.

## The five-bit quadratic-flag search

The general joint lower bound leaves $b=5,a=2,D=4$ as a possible improvement
on the degree-five subspace construction at precision $1/2$. The weighted
inverse's allowed seed exponents here are exactly

$$
\{1,2,3,4,5,6,8,9,10,17,18\}.
$$

A degree-four norm flag has seed degree at most two. Enumerating all 15
nonconstant quadratic monomials with the constant pinned to one gives
32,768 flags. Their total seed support weights are

| Total flag weight, including zero | Number of pinned flags |
|---:|---:|
| 8 | 155 |
| 12 | 5,208 |
| 16 | 18,259 |
| 20 | 8,680 |
| 24 | 465 |
| 32 | 1 |

An error budget of at most 15 nonzero fibers permits only the first three
rows. Input scaling partitions their 23,622 flags into 762 orbits; all have
31 elements. For each orbit the suite solves (1) with
$T=\operatorname{supp}Q\setminus\{0\}$.

| Total flag weight | Scalar orbits tested | Inverse-feasible orbits |
|---:|---:|---:|
| 8 | 5 | 0 |
| 12 | 168 | 0 |
| 16 | 589 | 0 |

Thus no candidate works when its inverse errors must lie inside the flag's
support. For flags of total weight 16 this is a full exclusion at the given
error budget, because the flag already occupies all 15 allowed nonzero
failures. Flags of weight 8 or 12 could still allow, respectively, eight or
four additional inverse-only error fibers outside their support. Those
enlarged covers were not searched. In particular, this result is not an exact
global five-bit optimum and does not prove erasure optimality in the first
open parameter tier.

There is a stronger Boolean comparator than a single subspace at the next
degree. At $b=5,a=2,D=5$, exhaustive enumeration of the ten-dimensional
Boolean seed space gives **11 missed fibers out of 31**, across all 1,024
seeds. Its witness has inverse degree five and flag degree four. Direct
evaluation in $\mathrm{GF}(1024)$ gives 363 missed addresses. Consequently a
degree-five field-valued certificate with 13 missed fibers (429 addresses)
would establish its own attainable parameters, but would not improve this
Boolean erasure optimum. This baseline is archived separately from the
degree-four search; no five-bit unrestricted optimum is claimed.

## Reproduction and adversarial controls

From the repository root:

```bash
python expeditions/058-weighted-norm/check_weighted.py > weighted-replay.json
python -O expeditions/058-weighted-norm/check_weighted.py > weighted-optimized.json
cmp weighted-replay.json weighted-optimized.json
cmp weighted-replay.json expeditions/058-weighted-norm/weighted-results.json
```

The suite uses Python's standard library and the finite-field, trace-basis,
and Gaussian-elimination helpers from 056 and 057. It is deterministic and
does not use removable Python `assert` statements. Ordinary and optimized
runs produce identical JSON.

The 39 support searches scan 114,368 normalized covers and solve 106,239 field
systems. All inverse, joint, and erasure winners are evaluated in the actual
larger field; their degrees are then computed by additive-cube Möbius
transforms. The field embedding is constructed by finding a root of the seed
modulus and checked against addition and multiplication. The independent
GF(4) control exhausts all 64 pinned field-valued truth tables and all eight
pinned Boolean flags for each extension factor. The GF(8) strict-gain control
uses direct coefficient enumeration instead of failure supports.

The integer cost identity is checked on 2,004 exponents. An explicit
$a=1$ mutant is rejected: the pinned lift of $G(Y)=Y$ is one at every nonzero
input and zero at the origin, hence has degree $b$, although naive exponent
subtraction would give zero. This guards the assumption $a\ge2$.

The results do not imply an asymptotic improvement, an optimal dependence on
precision, or a bound outside the norm family. They identify a real effect
of field-valued errors, show where the flag consumes it in the small census,
and leave a precisely described nonlinear-cover search at five seed bits.

- [Reproducible checker](check_weighted.py)
- [Exact output and certificates](weighted-results.json)
- [General spectrum and lower bounds](spectrum.md)
