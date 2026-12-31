# A weight-twenty six-flat forces a six-point half

Assume the [068 ten-space conditions](../068-projections/frontier.md).
Every affine five-flat meets the support S, hence costs ≥6, and
every six-flat costs ≥20 by [068](../068-projections/six.md).
The upper bound on |S| is not needed in this argument.

For a set of w positions on an affine n-flat, fix an origin and put
z(h)=Σₓ(−1)^h(x) over the positions, for binary linear forms h.
Character orthogonality gives Σ_{h≠0} z(h)²=w(2ⁿ−w).
If every half costs ≥L then |z(h)|≤w−2L for h≠0.

## The six-flat endpoint

Let B be a six-flat of weight 20. If a four-flat inside B is empty,
its three parallel companions partition the occupied points. Each
companion together with the empty one is a five-flat. Since 20<3·7,
some five-flat costs exactly six.

Suppose instead that every four-flat in B meets S. Every half then
spans its five-flat, so costs at least eight by the
[full-span k=2 bound](../067-two-factors/slices.md).
Consequently |z(h)|≤4 for h≠0 on B, and

    Σ_{h≠0} z(h)² = 880.

Write z(h)=20−2a(h) with a(h) the number of occupied points on
the one side of h. If the binary sum of the occupied vectors were
nonzero, 32 forms would have odd a(h), thus |z|≤2. This yields
at most 32·4+31·16=624, impossible. Hence each a(h) is even.
The nontrivial sums are now multiples of four, so exactly 55 have
absolute value four and the other eight vanish.

But the function h↦z(h)/4 modulo two is quadratic or lower.
Indeed a(h)/2 modulo two is binom(a(h),2) modulo two, the sum of
the products h(x)h(y) over unordered pairs of distinct occupied
points. Including h=0, where z=20, the function has weight 56.
Its complement has weight eight, impossible for a nonzero quadratic
on six bits. A quadratic term yields at least one position per
coset of its two coordinate directions by the nonzero second
difference, giving at least sixteen. Affine functions satisfy the
same bound. This proves the endpoint assertion.

## Propagation

Every seven-flat has weight at least 46 by the character estimate
with L=20. If the weight is 46 or 47, the same estimate with L=21
fails, so some six-half B has weight 20. Choose a five-half of B
with weight six as above. The other five-half of B costs fourteen.
In the opposite six-half B' of the seven-flat, the corresponding
two parallel five-flats each cost at least fourteen: joining either
one to the six-point half gives another six-flat. Thus the total
is at least 20+2·14=48.

## The eight-flat endpoint

The character estimate with L=48 gives 104 on eight bits. Suppose
equality holds. The 255 nontrivial sums have absolute value ≤8.
Their squared sum must be 104·152=15808, leaving a deficit of only
512 compared with 255·64. Write z=104−2a as above.

1. All a are even. Otherwise 128 odd weights have |z|≤6, already
   costing 128·28 in deficit.
2. Now z/4 modulo two is a quadratic function by the same
   pair-counting formula. It vanishes at the origin and every
   nonzero value costs at least 48 in deficit. Its weight is at
   most ten, below the minimum 64. Hence all z are multiples of eight.
3. Exactly 247 nontrivial sums have magnitude eight. But z/8
   modulo two is a polynomial of degree ≤4: a is divisible by four
   and a/4 modulo two equals binom(a,4) modulo two, by expanding
   (1+X)^a=(1+X⁴)^(a/4) over the binary field. Count four-subsets
   as above. At the origin z/8=13. The resulting polynomial has
   weight 248, so its complement weighs eight, below the minimum 16.

Here the general minimum 2^(n−d) follows by summing on cosets
of the coordinate directions of a highest monomial. Thus every
eight-flat costs ≥105. The character estimate now gives ≥222
on nine bits. This bound
suffices throughout.

| dimension | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|
| minimum used | 6 | 20 | 48 | 105 | 222 |

The [integer checks](checks.py) include the raw thresholds before
the endpoint improvements. No assumption of equal colors or
affine incidence regularity of S enters this step.
