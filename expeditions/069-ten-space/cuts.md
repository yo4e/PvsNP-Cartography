# Reduce to a balanced quadratic on one half

Use [the ten-space conditions](orientation.md) and the
[flat minima](seven.md) L₅,…,L₉ = 6,20,48,105,222.
Let f be a minimum nonzero binary projection of F, of weight w.

## Below twice minimum

On n=9 or 10 bits, a nonzero cubic of weight strictly below
2^(n−2) has one of the [Kasami–Tokura shapes](source-audit.md).
The following bounds concern the **total support of F** in that
n-flat, not just the displayed scalar weight. One row
for n=9 reaches 225 by counting the scalar support and the
other eight-flat alone.

| Type | scalar on 10 | total on 10 at least | scalar on 9 | total on 9 at least |
|---|---:|---:|---:|---:|
| one flat | 128 | 517 | 64 | 248 |
| half, rank 4 | 192 | 534 | 96 | 251 |
| half, rank 6 | 224 | 536 | 112 | 244 |
| half, rank 8 | 240 | 513 | 120 | 225 |
| XOR of triples | 224 | 546 | 112 | 259 |

For a codimension-three flat take the seven hyperplanes opposite
its label. Each outside point occurs four times. Add
⌈7L_{n−1}/4⌉ to the projected weight.

In the middle rows one half carries a quadratic consisting of r
disjoint pair products (polar rank 2r) and the other half contributes
at least L_{n−1}. Within the marked half the quadratic zeros
contain an (n−1−r)-flat by setting one variable per pair to zero.
Average its images under the finite affine group preserving the
quadratic q. This group acts transitively on the zeros: if q(p)=0
the involution x↦x+(1+B(x,p))p sends zero to p and preserves q,
where B is its polar. Thus at projected weight a add at least

    ⌈(2^(n−1)−a) L_{n−1−r} / 2^(n−1−r)⌉

on those zeros. Use zero for L₄. In particular at 240 the zeros
give 272·6/32=51 further points, yielding 240+222+51=513.

For the XOR of two triple products, impose one affine half-test
on each disjoint triple of variables, avoiding the all-ones value
in each. There are 49 such (n−2)-flats. Each point with neither
triple marked occurs 16 times, and each flat avoids the scalar
support. Add ⌈49 L_{n−2}/16⌉. The affine transformations used
in this count locate flats only. They never replace the field
argument Y in the degree conditions.

The ten-bit column leaves **256 or 264**. The nine-bit column
will control characters of those words.

## A four-piece constraint

If a nine-half carries one of the first four nonzero shapes,
one of its eight-flats is zero for f. Slice H by that direction.
All four restrictions of f are quadratic or lower: the pure cubic
part in the eight internal bits vanishes on the empty piece.
Their quadratic polars sum to zero, since the quadratic terms
vary affinely in the two label bits. The weights are 0,a,b,c
where a is the projected weight of the chosen half.

A quadratic on d bits of polar rank 2r is balanced or has weight
2^(d−1)±2^(d−r−1). Indeed in symplectic coordinates a nonconstant
linear term on the radical balances the word, and otherwise
completing the pairs gives the product of r sign means 1/2 up to
sign. This includes constants. Thus on eight bits the possible
weights are

    0, 64, 96, 112, 120, 128, 136, 144, 160, 192, 256.

At w=264 the only options up to swapping b,c are
(a,b,c)=(64,64,136),(120,0,144). Their respective polar ranks
(2,2,8),(8,0,6) violate subadditivity since any polar is the sum
of the other two. A zero nine-half is impossible too, since
factoring its indicator would require a quadratic of weight 264 on
nine bits. At w=256 and a=112 or 120 the only options are
(112,0,144),(120,0,136). The two zero eight-flats together form a
zero nine-flat for f. The four-piece test makes no claim for the
XOR type at 112.

## Character correlation at the two endpoints

Let x and y denote sums of a common nontrivial character on supp f
and S. Flip their common sign if necessary so x≥0. The side of
smaller projected weight has a=(w−x)/2 projected points and
(s₀−y)/2 points of S. By orthogonality and supp f⊆S,

    Σ xy = w(1024−s₀),   Σ x² = w(1024−w),   Σ y² = s₀(1024−s₀),

summing over nontrivial characters.

* At w=264, x>8 implies a<128. The only remaining type is XOR,
  giving y≤512−2·259<0. The small coordinates, by Cauchy–Schwarz,
  give Σ xy≤8√1023·512<264·512, impossible.
* At w=256 assume f has no empty nine-half. When x>0 the only
  options left are a=64,96 or XOR at 112. Respectively x is
  128,64,32 and y≤16,10,−6. Hence xy≤x²/4 for every character,
  impossible since (1024−s₀)/(1024−256)≥2/3.

Therefore f has weight 256 and is supported inside one nine-flat.
The [next step](balanced.md) uses the fact that f is a *minimum*
projection and distinguishes zeros of f from zeros of F.
