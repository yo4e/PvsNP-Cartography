# No binary projection at or below twice minimum

Assume the support S of an E-valued T(4) word F in the eleven-bit
field meets every affine six-flat and has size s≤512. Let f be any
nonzero binary projection of F, with weight w. Thus supp f ⊂ S and
f has binary degree at most four. I obtain **w>256** in this setting.

## Every seven-flat costs at least 20

Any seven-flat has full support span within it, since a proper span
would leave a six-flat empty. If it contains an empty affine five-flat,
use that one as label zero in [067's local line argument](../067-two-factors/short.md).
The other three parallel five-flats are all nonempty, since any two
empty parallel five-flats would give an empty six-flat. Removing the
pure internal top terms on the empty label gives T(3) on each.
Each costs at least six by [067's slice bound](../067-two-factors/slices.md),
and the line argument excludes three weights ≤7. Hence 6+6+8=20
is a lower bound. This use of the argument requires no global choice
of a single five-direction and no pin on the seven-flat.

If the seven-flat contains no empty five-flat, its six-flat halves
all have full support span. They have T(4) with k=2. The seven
independent affine test rows and at least one nonzero component row
are orthogonal across the two groups on the supported positions.
Thus each half costs at least eight. In dimension n with every
hyperplane side costing ≥L and total t, each nontrivial binary
character sum of the support has magnitude ≤t−2L. Orthogonality
gives t(2^n−t)≤(2^n−1)(t−2L)². In this second seven-flat case
the result is ≥21. Applying the same rule with the unconditional
bound 20 then gives the last three entries.

| n | L | last excluded t | left side | right side | minimum allowed |
|---:|---:|---:|---:|---:|---:|
| 7 | 8 | 20 | 2160 | 2032 | 21 |
| 8 | 20 | 46 | 9660 | 9180 | 47 |
| 9 | 47 | 103 | 42127 | 41391 | 104 |
| 10 | 104 | 221 | 177463 | 172887 | 222 |

The difference of left and right is concave and positive also at
t=2L, covering all intervening integers. In dimension six the
unconditional bound is six by nonemptiness and the same k=2 lemma.

## The strict low-weight cases

Use the binary Kasami–Tokura classification
([original paper](https://doi.org/10.1109/TIT.1970.1054545),
read here via [Gopalan, Klivans and Zuckerman, Theorem 9,
PDF p. 6](https://www.cs.utexas.edu/~klivans/rm.pdf#page=6)).
The threshold is strict and the weight in that restatement is
relative. On n=10 or n=11 bits take a nonzero binary restriction
of degree ≤4 and weight a<2^(n−3). The two forms at order four,
up to invertible affine changes, are as follows.

* On one codimension-two flat the function is a sum of t disjoint
  pair products, zero elsewhere, 1≤t≤4. The first case is an
  indicator of a codimension-four flat.
* After 4−t common affine indicator factors the function is the
  exclusive or of two products on disjoint groups of t variables,
  t=3 or 4.

In either form a=2^(n−3)(1−2^(−t)) by counting each block. Affine
changes serve only to locate flats. The degree conditions pairing
F and Y³F are always used in the original field positions.

Write Lᵢ for the bounds just proved at dimensions six through ten.
Here are lower bounds on S within the n-flat containing this projection.

| Form | t | contribution beyond a | n=10 total | n=11 total |
|---|---:|---|---:|---:|
| One flat | 1 | ⌈15 L_{n−1}/8⌉ | 259 | 545 |
| Pair sum | 2 | 3 L_{n−2}+15 L_{n−4}/6 | 252 | 554 |
| Pair sum | 3 | 3 L_{n−2} | 253 | 536 |
| Pair sum | 4 | 3 L_{n−2} | 261 | 552 |
| Exclusive or | 3 | ⌈49 L_{n−2}/16⌉ | 256 | 543 |
| Exclusive or | 4 | ⌈225 L_{n−2}/64⌉ | 286 | 606 |

For the one flat use the fifteen hyperplanes opposite the marked
label in the four-dimensional quotient. They avoid the projection
and cover each outside point eight times. For the pair sum count
the other three codimension-two flats. At t=2 there are ten zero
labels on the four coordinates of the quadratic. They contain
fifteen affine planes, with each zero label in six planes. A direct
check is to number the four-bit labels by binary value, take

    Z={0,1,2,4,5,6,8,9,10,15},

and select the four-subsets of Z with binary sum zero. Each plane
lifts within the marked codimension-two flat to an (n−4)-flat
disjoint from the projection, giving the additional term in that row.
In particular at n=10 the weight-96 row gets 96+141+15=252.
For an exclusive or take both t-bit groups away from their marked
values by one independent affine half-test each, allowing the
other bits to vary freely. The (2^t−1)² choices of tests give
(n−2)-flats avoiding the projection, with each point outside both
marked values covered 2^(2t−2) times, and no other points covered.
These arguments count only positions disjoint from the projected ones.

The n=11 column rules out 0<w<256. The n=10 column concerns
restrictions, including both possible shapes at weights 112 and 120.

## The endpoint by correlation

Suppose w=256. For a nontrivial character let z be its sum over
supp f and Z its sum over S. If z≠0 orient the common sign so
z>0. The half with fewer projected points has weight a=(256−z)/2
in f and b=(s−Z)/2 in S. If a=0, then b≥222, so Z≤68 at z=256.
Otherwise a is 64,96,112 or 120. For a=64 or 120 the table forces
Z≤0. At a=96 it gives Z≤8 at z=64, and at a=112 it gives
Z≤6 at z=32. In all cases, including z=0,

    z Z ≤ (68/256) z².

By summing over nontrivial characters and using containment and
orthogonality, this would require

    256(2048−s) ≤ (68/256) · 256(2048−256),

which is false even at s=512. We did not apply the strict weight
classification at the endpoint or assume a nonempty lighter half.

This deduction is internal to T(4) with no empty six-flat, using
the stated external binary classification. It does not address
the ten-dimensional support branch.
