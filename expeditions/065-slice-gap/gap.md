# A support gap for a pair with a common ratio

Let V be an affine binary h-space in a field E of characteristic
two. Write Y for the actual field element at each point, and take
an E-valued F on V. Assume both F and YF have binary degree ≤h−k.
Let S=supp F and w=|S|. All affine spans and cuts below are binary.

* For k=2, if 0<w≤8, the support is in a 3-flat D, where F=c+dY.
  Its weight is 7 or 8.
* For k≥3, if 0<w<5·2^(k−1), the support is in a (k+1)-flat D,
  where F=c+dY. Its weight is 2^(k+1)−1 or 2^(k+1).
* If the pair has degree ≤3, h≥6 and S spans V, then w>2^h/3.

The last assertion has a different threshold. Its six-bit endpoint,
including weight 21, is important. All three results allow the
ambient field to be larger than V. The condition on YF cannot be
discarded.

## Slicing facts

We can replace V by the affine span of a nonempty S, retaining k.
Extension by zero across one extra coordinate multiplies by one
affine indicator and increases either nonzero degree by one. This
uses coordinates adapted to the span. The field argument is still
the original Y. A zero function causes no issue. Restricting to
a hyperplane without confining the entire support reduces k by one.

If F and YF are affine on a flat, the linear part L of F satisfies
uL(v)=vL(u) for every two directions, by mixed differences. Thus
F=c+dY there. Such a nonzero function misses at most one point.

If S spans V, all proper hyperplane cuts in V meet S on both sides.
If one side fails to span that half, place its support in a
codimension-two flat. The other parallel piece of the half is
empty. The four parallel pieces now consist of an empty one and
three nonempty ones, since two pieces cannot span V. Each nonempty
piece is the support of a hyperplane slice, by adjoining the empty
piece to it. In particular, a lower bound on a nonzero slice weight
costs **three times** that bound here.

For k=2 and w≤8, the w pair columns (F(y),yF(y)) are distinct
and nonzero. Their binary rank is at least ⌈log₂(w+1)⌉. The
h+1 affine tests on the span annihilate every binary component
row, since a product of degree <h sums to zero. Thus

    h+1+⌈log₂(w+1)⌉ ≤ w,     h≥⌈log₂ w⌉.

Only w=7,8 and h=3 survive. Use the affine observation above.

## The quadratic case

For k≥3 and h=k+2, put K=2^(h−2). Write Y=y₀+z on the direction
space. Since F and zF are quadratic or lower, F=L(z)+zM(z)
for L affine and M binary linear into E. In coordinates
z=Σ eᵢxᵢ, absence of cubics in zF gives
e₁Fᵢⱼ=eᵢF₁ⱼ+eⱼF₁ᵢ for distinct i,j>1 on quadratic coefficients.
Take M₁=0 and Mⱼ=F₁ⱼ/e₁.

For each scalar λ, write d_λ for the dimension of the directions
u with M(u)=λu. The nonzero parts partition all 4K−1 nonzero
directions. For fixed u≠0 the equation F(z+u)=F(z), with origin
understood, has linear part uM(z)+zM(u), hence at most 2^d_λ
solutions for λ=M(u)/u. If Z counts zeros, then

    Z(Z−1) ≤ Σ_λ (2^d_λ−1) 2^d_λ.

If all dimensions are ≤h−3, the right side is ≤(4K−1)K/2.
If the maximum is h−2, that space is unique since h≥5, and all
other dimensions are ≤2. The sum is then ≤(K−1)K+12K. Both
bounds are strictly less than (3K/2+1)(3K/2) for K≥8.

Weight below 5K/2 means Z>3K/2. Some M+λ·id must have rank
at most one. Absorb λz² into L. At rank zero F is affine, and
a nonconstant affine map with more than 3K/2 zeros must have
a hyperplane of zeros, contradicting full span of the support.
At rank one write M(z)=cℓ(z) after the absorption. On the two
halves ℓ=0,1 the function is affine. Both halves must meet S.
Neither can have more than K zeros, so both must have exactly K
to exceed 3K/2 in total, by the power-of-two zero counts. Their
linear parts on ker ℓ would each have rank one, while their
difference is multiplication by c≠0, of rank h−1>2. Impossible.

## Induction for the gap

On the span, h<k is impossible and h=k would give constant
F and YF with F nonzero on more than one point. At h=k+1 use
the affine observation. We just handled h=k+2.

Suppose h≥k+3. A nonspanning slice would force w≥3(2^k−1)
by induction, already ≥5·2^(k−1). For k≥4 all slices spanning
their halves cost at least 5·2^(k−2) each, again by induction.
For k=3 each spanning slice has ≥9 points. Thus w=18 or 19 if
below 20. Every nonconstant Walsh sum of the indicator of S has
absolute value at most one, since it is a difference of the two
slice weights. Orthogonality requires the sum of squares of these
nonconstant sums to be w(2^h−w), larger than 2^h−1. This proves
the gap, using the k=2 result as the base.

## Full span in degree three

First h=6. If w≤21 and all slices span, then each slice has
≥9 points, so all nonconstant Walsh sums have absolute value
≤3. This violates w(64−w)≤63·9 for 18≤w≤21. In the other case
three pieces must each contain exactly seven points, and w=21.
They are supported on three 3-flats, one in each parallel 4-space,
with exactly one hole apiece by the k=2 result on the associated
5-space. Indeed the seven points span their 3-flat, placing it
inside their 4-space.

Identify all four pieces by a common 4-dimensional direction
space U. Write ℓᵢ for the nonzero binary linear part defining
the 3-flat in piece i, and F=cᵢ+dᵢY on it. Here dᵢ≠0 and the
three holes cᵢ/dᵢ are distinct. Summing the four restrictions
in the quotient coordinates takes two differences and leaves
degree ≤1. Hence their quadratic terms cancel. In degree two,
the three F contributions are ℓᵢ times dᵢz, where z∈U. Those
of YF are ℓᵢ times cᵢz+dᵢz². In particular z times the linear
map Σdᵢℓᵢ(z) is affine. Its mixed differences make that map a
scalar times z. But its binary rank is ≤3<4, so the scalar is
zero. The z² terms now cancel as well and the identical argument
gives

    Σ dᵢℓᵢ = Σ cᵢℓᵢ = 0.

The two coefficient rows are independent over E by the distinct
holes. Thus the binary forms have rank at most one over E, hence
over the binary field. All three forms coincide. Their common
kernel has dimension three, so three parallel 3-flats span at
most five dimensions, a contradiction.

Finally let h≥7. A nonspanning cut would cost at least
3(2^(h−3)−1)>2^h/3 by the gap on each piece with k=h−4.
If all cuts span, apply the degree-three result at h−1 to
both halves. This completes the induction.
