# A quadratic gap with two allowed top factors

Let H be a binary affine n-flat in a field of characteristic two, Y
its field argument, and

    F = L + YM + Y²N

with L,M,N field-valued affine. Suppose the support spans H.
We will use the following bounds. They need no weighted tests.

| n | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|
| upper bound on zeros Z | 14 | 25 | 40 | 82 |
| lower bound on weight | 18 | 39 | 88 | 174 |

## Large flats

Translate the origin, make M,N linear by absorption into L, and
write z for the direction variable. Use the polar form

    B(x,z) = xM(z)+x²N(z)+zM(x)+z²N(x).

Call a direction space isotropic if B vanishes on it in both slots.
For independent binary directions x,y with B(x,y)=0, the common
kernel of B(x,·),B(y,·) is isotropic. Indeed the columns
p(x)=(x,x²), p(y)=(y,y²) are independent over the field. The
matrix D taking them to (M(x),N(x)), (M(y),N(y)) is symmetric
by B(x,y)=0. Belonging to the common kernel is exactly the
equation (M(z),N(z)) = Dp(z), proving the assertion.

On any isotropic U of dimension ≥2 subtract that Dp from (M,N)
and absorb the resulting diagonal terms into L. Thus M,N vanish
on U, and F is affine on each U-coset. Two such linear parts
differ by a map u ↦ au+bu² on U. If U is maximal isotropic and
the cosets are distinct then (a,b) is nonzero, since otherwise
the coset difference extends U isotropically.

Let t be the largest dimension of a flat of zeros, assuming Z>0.
If t≥3 its direction is isotropic and every other parallel coset
has at most two zeros. Indeed its linear part is au+bu² and no
second parallel coset is all zeros by maximality of t. Since
full span forces t≤n−2,

    Z ≤ 2^t + 2(2^(n−t)−1) ≤ 2^(n−2)+6

by the endpoints. Henceforth t≤2. If the greatest isotropic
dimension T is at least four, F has at most four zeros on each
parallel T-flat by affinity, so Z≤2^(n−2). Take T≤3.

## Counting pairs when no three-flat vanishes

For a nonzero u let Kᵤ be the kernel of B(u,·), dᵤ its dimension,
and bᵤ the number of unordered pairs of zeros differing by u. The
first point must belong to the affine solution set of ΔᵤF=0, a
coset of Kᵤ if nonempty. Modulo the line of u the pair classes
cannot contain an affine plane, whose full preimage would be
eight zeros on a three-flat. Thus their unordered differences
are distinct, giving

    choose(bᵤ,2) ≤ 2^(dᵤ−1)−1,      choose(Z,2) = Σ_{u≠0} bᵤ.

For dᵤ from 1 through 7 the upper bounds are 1,2,3,4,6,8,11.
If dᵤ=n then ΔᵤF is constant. A nonzero constant gives bᵤ=0,
while a zero constant gives Z=2bᵤ, already sufficient by the
same bound (at d=8 it gives bᵤ≤16 and Z≤32). Exclude this period case.

At n=8 use 255·11 pairs. At n=5,6,7 if no dᵤ=n−1 occurs, use
31·3, 63·4, 127·6 pairs respectively. These suffice. Otherwise
fix dᵤ=n−1. For each v in Kᵤ other than 0,u the common-kernel
argument gives dᵥ≤T+1≤4. This gives at most 30·4+33·6=318
pairs at n=6 and 62·4+65·8=768 at n=7, again sufficient.

## Five dimensions

For T≤2, the fourteen v in Kᵤ other than 0,u have dᵥ≤3. Each
has at most four w outside Kᵤ with B(v,w)=0. Counting in the
opposite order, each such w has 2^(d_w−1)−1 nonzero neighbors
in Kᵤ, none equal to u. For d_w≤4 the table implies

    b_w ≤ 9/4 + (2^(d_w−1)−1)/4.

Hence choose(Z,2) ≤ 14·3+4+16·9/4+14·4/4=96, forcing Z≤14.

For T=3 take the four affine restrictions on cosets of a maximal
isotropic three-space. Their linear parts sum to zero by affine
dependence on the two label bits. Each pair differs by a map of
rank at least two by the large-flat argument. If all four had
rank one, writing them as σᵢℓᵢ with nonzero binary forms ℓᵢ,
both the σᵢ and the ℓᵢ would be pairwise distinct. Four distinct
nonzero binary forms in dimension three have rank three, so the
only relation up to field scalar has binary coefficients. The
four distinct nonzero σᵢ cannot supply such a relation. Thus
at least one restriction has at most two zeros (rank zero also
works because there is no zero three-flat). The others have at
most four each. This proves Z≤14 and finishes the table.

The five-dimensional threshold cannot be increased from these
hypotheses. On a linear five-space fix u≠0, write z²+uz=P+Q
by projecting its four-dimensional image onto complementary
binary planes, and take F=PQ=(z²+uz)P+P². Its weight is
2·3·3=18. Each punctured plane spans its plane affinely, so
the support spans the full five-space.
