# Output dimension, flat components, and weighted quadratic products

Status: written internal deductions, independently attacked and accompanied by
bounded computational controls. Novelty remains unknown. No proof-assistant
verification or new asymptotic verifier construction is claimed. The
norm–trace family in Section 6 is known and is used as a sharpness control.

The mathematical change from 059 is a degree lower bound for extrapolating
its construction with a fixed number of products as the seed dimension
grows. There are two distinct obstructions: one applies in every Boolean
degree when a flat survives in a scalar output component; the other applies
to quadratic products even when their amplitudes and factors are dependent.

## 1. Setting, rank, and the charged cover

Let `E = GF(2^b) subset F = GF(2^(ab))`, with `a,b >= 2`, and put

    q = 2^b,   M = q-1,   nu = (2^(ab)-1)/(q-1),   N(x)=x^nu.

Let `G:E -> F` be nonzero, with `G(0)=0`, and let `R=1+G`. The pinned
reciprocal lift is `U(0)=0`, `U(x)=G(N(x))/x` for nonzero `x`. If

    G(Y) = sum_(e=1)^M c_e Y^e

is its canonical polynomial, its exact degree is

    D = C_a(G) = max_(c_e != 0) [a wt_2(e) + v_2(e) - 1].    (1)

This is the spectrum proved in [058](../058-weighted-norm/spectrum.md).
All coefficients may lie in `F`. Write

    r = dim_GF(2) span {G(y):y in E},       rho = min(r,b).

This is the rank of the **output span**, not the logarithm of the number of
attained values and not a count of nonzero polynomial coefficients.

The residual span is `span R(E)=span({1} union G(E))`, because `R(0)=1`.
It has dimension `r` or `r+1`. If `G` has even one successful seed, then
`1` belongs to `G(E)` and the two spans coincide. In particular they
coincide under every positive-success precision hypothesis used below.

A seed error set is `{y != 0:G(y) != 1}`. Each seed point corresponds to
an entire norm fiber of size `nu`. For an arbitrary initially nonsymmetric
word, the conclusions can be applied after the weighted averaging from
058, provided the allowance is a **complete norm-fiber cover**. That
averaging preserves the degree and correctness outside the cover. It does
not promise to preserve the original word's output rank or its number of
individual errors inside the cover. Rank restrictions in this note refer
to `G` after it has been put in norm form.

The zero seed is excluded from the notation `D=C_a(G)`; it misses every
nonzero seed and cannot satisfy the high-success hypotheses considered here.

## 2. A sharp rank-sensitive Boolean projection bound

For every binary-linear map `lambda:F -> GF(2)` such that `lambda G` is
nonzero,

    C_a(lambda G) <= C_a(G) + min(r,b) - 1.                 (2)

Thus the previous universal `b-1` degree loss improves to `r-1` whenever
the image span is small. The functional need not fix one for (2). When
`lambda(1)=1`, every old success remains a success, so (2) converts the
reciprocal into a Boolean-erasure reciprocal without adding error fibers.

### The coefficient recurrence

Let `V=span G(E)`. Its subspace vanisher is

    L_V(Z)=product_(v in V)(Z+v)=sum_(i=0)^r alpha_i Z^(2^i),
    alpha_0 != 0.

It is linearized, by adjoining one binary basis vector at a time; its
linear coefficient is nonzero because its roots are distinct. Since
`L_V(G(y))=0` for every `y in E`, the reduction of `L_V(G(Y))` modulo
`Y^q-Y` is the zero canonical polynomial.

Let `sigma(e)` be multiplication by two modulo `M`, with representatives
`1,...,M`. Thus `sigma(M)=M`. On any orbit, write
`c_j=c_(sigma^j(e))` and extend this sequence periodically. Coefficient
comparison gives

    alpha_0 c_j + sum_(i=1)^r alpha_i c_(j-i)^(2^i) = 0.     (3)

Consequently, **r consecutive zero coefficients force the whole orbit to
be zero**. If the orbit has length at most `r`, such a block already
contains every position. Otherwise (3), with `alpha_0 != 0`, propagates
the zero block forward. This handles short orbits and the fixed orbit
`e=M`; it does not silently treat all orbits as having length `b`.

### From zero blocks to weighted degree

Every exponent in a rotation orbit has a common binary weight `w`. Let
`g` be the largest cyclic run of zero bits in that orbit. The largest
trailing-zero count is `g`, so completion of the whole orbit has cost

    a w + g - 1.

If `g >= r-1`, take the `r` consecutive rotations whose trailing-zero
counts are `g-r+1,...,g`. In an active orbit at least one of their
coefficients is nonzero by (3), forcing actual cost at least
`a w+g-r`. If `g<r-1`, any active coefficient has cost at least `a w-1`.
In both cases the cost increase from completing an active orbit is at
most

    min(r-1,g) <= min(r,b)-1.                               (4)

The all-ones orbit has `g=0` and causes no exception to this estimate.

Every binary-linear map on `F` has a linearized polynomial representation
`lambda(Z)=sum_j beta_j Z^(2^j)`. For example, existence follows from
dimension counting and injectivity of the linearized-polynomial evaluator:
a nonzero polynomial of degree less than `|F|` cannot vanish on all of
`F`. Composing this representation with `G` rotates its exponents and
can cancel positions, but cannot activate a previously absent orbit.
Applying (4) to every active orbit proves (2).

The subspace-vanisher and linearized coefficient-gap mechanism has prior
literature; the source audit identifies a closely related linearized-gap
lemma. The passage to arbitrary nonlinear exponent orbits and to the
weighted reciprocal cost is the scoped deduction made here. No priority
claim is inferred from giving a self-contained proof.

### Sharpness at every output rank from one through b

Choose an arbitrary binary subspace `W <= E` of dimension `b-r`, with
`1<=r<=b`, and let

    G(Y)=gamma L_W(Y),       gamma in E*.

The kernel of the linearized map `L_W:E->E` is exactly `W`, so its image
span has dimension `r`. Its highest exponent is `2^(b-r)`, giving

    C_a(G)=a+b-r-1.

Every nonzero Boolean projection of this map is a nonzero binary-linear
functional on `E`. It therefore has the form
`Tr_(E/2)(beta Y)`, with `beta!=0`, and has all linearized exponents
`1,2,...,2^(b-1)` present. Its weighted reciprocal cost is `a+b-2`.
The difference is exactly `r-1`. Scaling by a suitable `gamma` makes one
nonzero image value equal to one, so sharpness also permits a functional
fixing one and a nonempty success set. It does not establish a sharp
high-precision tradeoff: these linearized examples need not succeed often.

### A flag endpoint that must remain visible

For a Boolean seed `H`, its natural flag is `1+H(N(x))`. If its canonical
polynomial excludes `Y^M`, every active orbit has a zero bit, so its
reciprocal orbit cost `a w+g-1` is at least its flag cost `a w`. The flag
therefore fits the same cap. If `Y^M` is active, the reciprocal can have
degree `ab-1` while the flag has degree `ab`.

Thus (2) is always a **reciprocal** bound. It gives a joint Boolean-erasure
pair at cap `D+rho-1` whenever this cap is below `ab-1`. If this cap equals
`ab-1`, one more degree can be needed; if it is at least `ab`, the flag
already fits. This is consistent with the separate
[free-flag residue statement](../059-separated-errors/theory-free-flag.md).

## 3. One flat component already limits the gain

Suppose some binary-linear functional `lambda` has

    lambda(R(y)) = 1_A(y),

where `A` is a proper nonempty affine flat of codimension `h`,
`1<=h<=b`. The flat need not contain the origin. Then

    C_a(G) >= (a-1)h+b-rho.                                (5)

Indeed, evaluating at zero gives `lambda(1)=1_A(0)`, and therefore

    lambda G = 1_A + 1_A(0).

This is a nonzero pinned Boolean seed. Its positive canonical coefficients
are those of `1_A`. The latter has Boolean degree `h` and vanishes on
`q-2^(b-h)` points. Its leading exponent is therefore at least
`q-2^(b-h)`. That threshold has its first `h` bits equal to one. Any
strictly larger exponent has more than `h` ones, so the degree condition
forces the leading exponent to be exactly

    q-2^(b-h).

Its cost is `(a-1)h+b-1`. No other exponent has larger cost: for an exponent
of weight `w<=h`, its trailing-zero count is at most `b-w`, giving cost at
most `(a-1)w+b-1`. Hence

    C_a(1_A+1_A(0)) = (a-1)h+b-1.                           (6)

Combine (6) with (2) to obtain (5). The singleton case `h=b` is included;
its reciprocal cost is `ab-1`. The case `h=0` is excluded because the
projected pinned seed would be zero.

### Independent amplitudes on arbitrarily overlapping flats

Suppose

    R = sum_(i=1)^t gamma_i 1_(A_i),       R(0)=1,

where the nonzero amplitudes `gamma_i in F` are binary-linearly independent
and each `A_i` is a proper nonempty affine flat of codimension `h_i`.
No independence is required among the defining linear forms. Flats may
overlap, be parallel, or have dependencies among their indicators.

For each `i`, a binary-linear output functional can isolate `gamma_i`
and kill the other amplitudes. Thus (5) applies to every `A_i`:

    D >= (a-1) max_i h_i + b-rho
      >= (a-1) max_i h_i + b-t.                            (7)

Only `r<=t` is claimed; independence of amplitudes does not by itself make
the scalar indicator functions independent, and `r=t` is not automatic.

Because amplitudes are independent, the support of `R` is exactly the
union of the flats. If nonzero-input error is at most `2^(-s)`, with
`1<=s<=b`, integrality and the origin pin give
`|supp R|<=2^(b-s)`. Every flat in the union then has `h_i>=s`.
Writing `D_flat=(a-1)s+b-1`, (7) implies

    D >= D_flat-(rho-1) >= D_flat-(t-1).                    (8)

To save `Delta` degrees below this flat benchmark, this construction class
needs output rank and number of independent amplitudes at least
`Delta+1`. A fixed number of such weighted flats cannot produce an
unbounded additive gain merely by changing their geometry or orientations.

This is not a conclusion about all low-rank residuals. A scalar component
of a general residual need not be a flat, and dependent amplitudes can
cancel portions of a union. Section 6 gives a rank-one nonflat family
which beats the original fixed-split flat benchmark.

For the three-flat construction of 059, `r=3`, `h_i=2`, so

    D >= 2a+b-5.

At `a=2`, this is `D>=b-1`, sharp at the original `b=5,D=4` witness.
It prevents that three-independent-amplitude flat geometry from retaining
cap four for any `b>=6`, even after arbitrary changes of orientation.

## 4. Quadratic products: dependencies do not remove the obstruction

There is a separate result which removes amplitude independence, but is
restricted to quadratic products. Suppose

    G(y) = A_0(y)
           + sum_(i=1)^t alpha_i l_(2i-1)(y) l_(2i)(y),     (9)

where `A_0:E->F` is arbitrary binary affine, each `l_j:E->GF(2)` is binary
affine, every `alpha_i in F*`, and `G(0)=0`. Assume the quadratic part of
`G` is **nonzero**. Factors and amplitudes may have arbitrary dependencies.
Then

    C_a(G) >= max(2a-1, 2a+b-t-2).                          (10)

This extends the independent-factor obstruction of 058 to arbitrary
factor overlap and dependence. It does not assert that (9) with small
`t` represents every vectorial quadratic.

### Proof

Write the linear part of `l_j` as `Tr_(E/2)(beta_j y)`. Constants in the
factors and the summand `A_0` affect only affine coefficients, so they
cannot cancel a quadratic coefficient. Define rows

    v_j = (beta_1^(2^j),...,beta_(2t)^(2^j)),   0<=j<b,

and the alternating form on `F^(2t)`

    B(u,v) = sum_i alpha_i
             (u_(2i-1)v_(2i) + u_(2i)v_(2i-1)).

It is nondegenerate: its matrix consists of invertible two-by-two blocks.
Expansion of (9) shows that for `p<q` the coefficient of
`Y^(2^p+2^q)` is exactly `B(v_p,v_q)`. Terms with `p=q` reduce to
linearized exponents, including the wrap `Y^(2^b)=Y`.

Let `d=dim_GF(2) span{beta_1,...,beta_(2t)}`. Any `m` consecutive Moore
rows have rank `min(m,d)` over `F`, and all rows span one `d`-dimensional
space `V`. To see the row-rank assertion for `m<=d`, a dependence would
give a nonzero linearized polynomial of degree at most `2^(m-1)` vanishing
on the binary span of `d` independent, appropriately Frobenius-shifted
field elements. This contradicts its `2^d` roots. Binary column relations
persist under Frobenius, so the full rank cannot exceed `d`.

First suppose `t<=b-1` and consider the final `t+1` rows, indexed from
`b-t-1` through `b-1`. If all their pairwise `B` values were zero:

* If `d>t`, they would span an isotropic space of dimension `t+1` in
  a nondegenerate alternating space of dimension `2t`. This is impossible:
  an isotropic `W` satisfies `W subset W^perp` and hence `dim W<=t`.
* If `d<=t`, these rows span all of `V`. Their pairings being zero would
  give `B|_(V x V)=0`, forcing every quadratic canonical coefficient to
  vanish. This contradicts the nonzero quadratic-part assumption.

Some pair `p<q` therefore survives with `p>=b-t-1`. Its weighted cost is
`2a+p-1>=2a+b-t-2`. Every nonzero quadratic also has cost at least
`2a-1`. For `t>=b`, that elementary bound is already stronger than the
second expression in (10), completing the proof.

A brief refinement records the same reasoning more precisely. If the
restriction `B|V` has rank `2u>0`, its largest isotropic dimension is
`d-u`. Taking the final `d-u+1` Moore rows gives
`C_a(G)>=2a+b-d+u-2`. Since `dim rad(V)<=2t-d`, one has `d-u<=t`,
recovering (10). The simpler bound (10) is sufficient for the present
scientific conclusion.

### Consequences and necessary exclusions

At `a=2,D=4`, every representation (9) of a nonzero quadratic seed needs

    t >= b-2.

Therefore three weighted products cannot retain degree four beyond five
seed bits, even with dependent amplitudes, dependent factors and arbitrary
affine corrections. This closes the precise growing-dimension version of
the three-product idea opened by 059. It does not rule out a number of
products growing with `b`, higher-degree constructions, or a different
spectral mechanism.

The nonzero-quadratic condition cannot be deleted. With one repeated
factor, `l(y)^2=l(y)` is linear. A nonzero binary linear functional has
cost `a+b-2`, below the putative bound `2a+b-3` at `t=1`.

The requirement that the factors be **binary-valued** is also essential.
Allowing field-valued linearized factors gives `G(y)=y*y^2=y^3` with
one product and cost `2a-1` for every `b`. This violates the proposed
`2a+b-3` bound whenever `b>2`; it is not a representation of the form (9).
Higher-degree summands are also outside (9): after reduction to canonical
field polynomials, they can affect the quadratic coefficient positions used
by the proof. The theorem allows an arbitrary affine correction, not an
arbitrary additional function.

## 5. A precision consequence for arbitrary output ranks

The projection lemma also gives a necessary bound without a flat-component
or quadratic-product assumption. Let `1<=s<=b` and suppose

    #{y in E*:G(y)!=1}/(q-1) <= 2^(-s).

Put `m=b-s+1` and define the integer bound

    B_(a,b,s) = a(s-1)-2
                + min_(1<=j<=m) [a j + ceil(m/j)].          (11)

Then

    D + rho - 1 >= B_(a,b,s),                              (12)

and, more coarsely,

    D + rho >= a(s-1) + 2 sqrt(a(b-s+1)) - 1.               (13)

To prove this, choose `lambda(1)=1` and set `H=lambda G`. By (2), its
Boolean-erasure reciprocal has cost at most `D+rho-1`, and its failures
are a subset of the original failures. The nonzero polynomial `1+H`
has at least `q-2^(b-s)` roots. Its leading exponent `e` therefore has
at least `s` consecutive initial one bits. Write its weight as
`w=s+j-1`, where `1<=j<=m`.

At most `j` cyclic zero gaps can be nonempty: the run of `s` ones uses
up `s-1` of the potential gaps. The `b-w=m-j` zero bits therefore have
a gap of length at least

    ceil((m-j)/j) = ceil(m/j)-1.

Booleanity forces the complete Frobenius rotation orbit to occur. One
rotation consequently has cost at least

    a(s+j-1) + ceil(m/j) - 2.

Minimizing over `j` yields (11)-(12). The all-ones endpoint is included:
`j=m` gives cost `ab-1`. Finally `a j + m/j >= 2 sqrt(a m)` gives (13).
This is a norm-weighted variant of the earlier Boolean-erasure gap argument,
combined with the rank-sensitive projection. It is not a new unrestricted
inverse lower bound beyond the stated norm and cover hypotheses.

For the previously named scaling `a=v`, `b=v^3`, `s=v^2`, 058 already
forces inverse degree at least `v^3+v-1`. Hence an `O(v^2)` inverse at
this particular norm split is already excluded. The new implication is
about approaching the remaining lower frontier: if

    D <= a s + C a = v^3+C v

for a fixed constant `C`, then (13) forces

    r >= 2v^2-O(v).

Thus a bounded-dimensional output span cannot reach that frontier. This
does not exclude every constant-factor improvement on the flat construction,
whose degree is about `2v^3`; (11) is much smaller than that benchmark.
No improved full 055 verifier degree follows from these necessary bounds.

## 6. Known norm–trace quadratics give a sharp growing-dimensional control

Take `b=2h`, let `E_0=GF(2^h) subset E`, and choose `c in E_0*`. Define

    G(y)=Tr_(E_0/2)(c y^(2^h+1)).                           (14)

This is the classical quadratic norm–trace / Niho bent family, explicitly
listed in Carlet's monograph, printed p. 247. Its use here is a reconstruction
and sharpness control, not a new construction. The standard quadratic
normal-form equivalence is discussed there on printed p. 229.
[Author-hosted source](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf).

The canonical polynomial is

    sum_(j=0)^(h-1) c^(2^j) Y^(2^j+2^(h+j)).

Every term has weight two and trailing-zero count `j`. Hence

    C_a(G)=2a+h-2.                                         (15)

Its norm values in `E_0*` have exactly `2^h+1` preimages. There are
`2^(h-1)` nonzero trace-one values of `c y^(2^h+1)`, giving exactly

    #{y:G(y)=1}=2^(2h-1)+2^(h-1).

Thus the residual support has size `2^(2h-1)-2^(h-1)`, including zero,
and its nonzero-input error is strictly below one half. Its output span
has dimension one, but its residual is not an affine-flat indicator when
`h>=2` (its support size is not a power of two).

The polar form of (14) is

    (y,z) -> Tr_(E_0/2)(c(y^(2^h)z + yz^(2^h))).

For `y!=0`, put `z=yt`. The inner expression becomes
`c N_(E/E_0)(y)(t+t^(2^h))`. Relative trace `t+t^(2^h)` is onto `E_0`,
so this is not the zero binary functional. The polar form is therefore
nondegenerate, of rank `2h`. Symplectic elimination gives a representation
by `h` products of binary linear forms plus a binary-affine term. A sum
of `t` binary products has polar rank at most `2t`, so `h` is also the
minimum such product count. Substituting `t=h,b=2h` in (10) gives exactly
`2a+h-2`, proving sharpness of the product bound on this infinite family.

The natural flag has degree `2a`. For `h>=2`, this is at most (15), so
the same degree attains a joint pair. At `h=1`, the inverse degree is
`2a-1` and the exact flag has degree `2a`; the extra-degree endpoint is
not suppressed.

Finally, composing norms through `E` identifies (14)'s full lift with the
older 057 construction using the smaller seed field `E_0` and extension
factor `2a`. It can beat the original fixed-split codimension-one flat
cost `a+2h-2` when `h>a`, but this is an already available change of norm
factorization. It shows why the stronger claim “few output amplitudes
alone prevent improvement over flat covers” would be false. Here the
amplitude rank is one while the number of binary products grows as `b/2`.

## 7. Scientific disposition

The three-product extrapolation is parked: while its quadratic part remains
nonzero, neither changes of field weights nor dependencies among binary
factors can make it a bounded-degree family as `b` grows. For independent
weighted flat indicators in any degree,
unbounded degree savings require an increasing number of output amplitudes.
For arbitrary seeds, (2) and (12) give explicit necessary output-rank costs,
without classifying all high-success nonlinear supports.

The open frontier is a different mechanism: an increasing product family
whose coefficient cancellations and support precision can both be controlled,
or a residual with no flat scalar components and enough output dimension
to evade the projection bound. The known norm–trace family checks the scale
of the quadratic obstruction but does not improve the current asymptotic
compiler bound. Finite calculations are controls of these written proofs,
not their replacement; no general quadratic classification is asserted.
