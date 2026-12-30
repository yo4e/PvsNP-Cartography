# Eight points on a generic four-flat

Use the [067 moment convention](../067-two-factors/moments.md) on a
four-dimensional binary direction U in E = GF(2¹¹). Assume that
β(u∧v) = uv²+u²v is injective on the binary exterior square.
The field point is Y=t+u. The slice conditions are

    Σ F = Σ u F = Σ Y³ F = 0,

where the middle sum uses binary coordinates of u, giving an E-valued
vector. These equations are equivalent to T(2) by summation duality.
Write A for the E-valued bivector with entries Σ F uᵢuⱼ for i<j.
Then β(A)=0 using the E-linear extension of β. Indeed only quadratic
terms of Y³ contribute. The bivector and this test are invariant under
translation, although the additional moment B=Σ Y³F u need not be.

Here is the list at weight eight. For full span, r denotes the binary
dimension of the span of the output values. The last column counts the
nonzero binary projections of A of each alternating rank, considering
linear functionals on that r-space.

| Support of F | r | rank 2, rank 4 |
|---|---:|---:|
| Four parallel pairs | 2 | 3, 0 |
| Four parallel pairs | 3 | 7, 0 |
| A plane and two pairs of different directions, equal outside values | 2 | 1, 2 |
| A plane and two pairs of different directions, unequal outside values | 3 | 5, 2 |

If the support does not span, it fills a three-flat and F there is
c+eY+fY² without a root on that flat by factoring the outside indicator
and applying T(1). The converse holds. In the full-span list below,
keep all the indicated nonvanishing conditions and the test β(A)=0.
These are sufficient as well as necessary, since the affine sums
vanish in each description. The formulas use coordinates after any
indicated translation. For B, use the actual field argument t+u at
every point, including the translation in t.

## Find the plane

The five independent affine tests on the eight points are orthogonal
to all component rows. Hence r≤3. A binary component is supported on
an even set whose vector sum vanishes, and has weight ≥4 if nonzero.
At r=1 the binary support indicator has bivector zero by injectivity of
β. Together with the affine tests this gives degree ≤1 on four bits by
summation duality, impossible for a full-span eight. At r=2 or 3 the
average nonzero projected weight is 8·2^(r−1)/(2^r−1)<6. Some
component has weight four. Its four positions sum to zero, hence form
an affine plane P.

Translate P to a linear plane. The sums of F in the other three
P-cosets coincide by the first moments in U/P. The four outside points
cannot be in one coset by full span. The allocation 3,1,0 contradicts
equality of these sums. In case 2,1,1 write the points q,q+a,z,s
with a in P, and put p=q+z+s in P. Replace P by the affine plane
q,q+a,p,p+a. The other two original P-points form a pair parallel
to this new plane, and so do z,s since z+s=q+p. These two pairs
occupy distinct cosets by full span. This leaves allocation 2,2,0
in every case, after another translation if needed.

## Four parallel pairs

When the two outside differences agree, the eight positions consist
of four h-pairs for a nonzero h in U. Write these

    {pᵢ,pᵢ+h}    for i=0,1,2,3.

The classes of the pᵢ are an affine basis of U/⟨h⟩ by full span. The
affine tests there make the two values on each pair equal, say cᵢ≠0.
The remaining constraint and bivector are

    Σ cᵢ=0,          A=Σ cᵢ h∧pᵢ.

Translate p₀ to zero. Then the three remaining bivectors are a basis
of h∧U and the three corresponding coefficients span the output
space. Every nonzero scalar projection is decomposable, of rank two.
The total binary sum of the eight positions is zero.

## Unequal outside differences

Otherwise write P=⟨a,b⟩ with outside pairs {q,q+a} and {s,s+b}.
Here the classes of q,s are independent mod P. Equality of the three
outside sums forces constant values α,γ respectively on the two
pairs, both nonzero. Solving the remaining affine equations gives

    F(ia+jb)=c+iγ+jα,     c outside the binary span of α,γ,
    A=α a∧q + γ b∧s + (c+α+γ) a∧b.

Indeed the sum over P must vanish and the first moments in its two
directions must be α and γ. The coefficient c is free in those
affine equations. The cube test fixes it by β(A)=0 since β(a∧b)≠0.
The binary sum of the eight positions is a+b≠0.

The three displayed bivectors are independent. A nonzero binary
combination has rank four exactly when both of the first two
coefficients are one, by the Pfaffian in the basis a,b,q,s.
There are two such projections in either case. The number of
remaining nonzero projections is one for α=γ and five otherwise,
as recorded in the table.

## Checks

[weight_eight.py](weight_eight.py) enumerates the possible supports
on the four-bit cube, independently looking for the two geometries
by tests on the subsets. It also constructs an example of each row
on one generic field direction, checking all affine and cube sums,
the two degree tests and projected ranks. The support count ignores
amplitudes beyond the necessary affine relations. The field examples
are existence checks for individual slices. They give no simultaneous
realization on different labels.

Run `python3 -B weight_eight.py`. The [transcript](weight_eight.txt)
splits 12,870 supports into 30 three-flats, 1,920 full-span sets
with a forced zero, 840 parallel-pair sets and 10,080 unequal
sets. The calculation uses only Python integer operations.
