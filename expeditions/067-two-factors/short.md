# Three small slices cannot lie on a label line

This is a local, internal argument. All spaces, ranks and tensor products
are binary unless indicated. Let U be a five-dimensional direction space
in a finite field E of characteristic two. Write Y for the **actual** field
point. Take a seven-dimensional affine flat consisting of four U-cosets
labelled 0, x, y, z=x+y. The labels use affine coordinates, so label 0
need not contain the field zero. Suppose

* F and Y³F have binary degrees at most four and five on this flat,
* F vanishes throughout label 0, and all three other slices are nonempty,
* the support spans the seven-flat.

Then at least one of the three nonempty slices has weight at least eight.
For a largest empty five-flat, a second empty parallel slice or a
nonspanning support on these four labels would give an empty six-flat.

## Slice moments

Choose a common affine coordinate system with position Y=tᵢ+u on slice i,
where u runs over U and the origins tᵢ depend affinely on the label. Write
Fᵢ(u)=F(tᵢ+u). Vanishing on label 0 removes the pure u-terms of degrees
four in F and five in Y³F. Thus the two restrictions have degree at most
three and four. Their coefficients in these respective top degrees are
linear in the two label bits. On each slice this gives

    Σ Fᵢ = Σ Fᵢ ℓ = Σ Y³Fᵢ = 0

for every binary linear form ℓ on U. In particular Σ Fᵢ u = 0 in E⊗U.
Here and below sums run over u∈U with Y=tᵢ+u. Define

    Aᵢ(ℓ) = Σ Fᵢ ℓ(u) u ∈ E⊗U,
    Bᵢ(ℓ) = Σ Y³Fᵢ ℓ(u) ∈ E.

Only top degrees contribute on summing over five bits. Both maps on
slice z are therefore the sums of the corresponding maps on x and y.
By the vanishing sums, either half of the slice cut by ℓ gives the
same unweighted first and cube moments Aᵢ(ℓ) and Bᵢ(ℓ).

Testing Aᵢ(ℓ) against a second form gives a symmetric alternating
bilinear map, since ℓ²=ℓ. Thus after projecting E linearly to the
binary field, Aᵢ is a bivector on U. For example, the first moment map
of a constant α on an affine two-plane of direction ⟨p,q⟩ is

    ℓ ↦ α (ℓ(p)q + ℓ(q)p).

Indeed expanding the sum on the two coordinates extracts their product
coefficient. We call this α times the bivector p∧q. Its binary direction
space is the image of the contraction map for α=1.

## The short slices and their contractions

Assume for contradiction that each nonempty slice has weight at most
seven. Write Vᵢ⊂U for its support span direction. Here is a derivation
of the shapes required below. On w supported positions of affine span h,
the h+1 independent affine tests annihilate all component rows of Fᵢ.
If the binary span of the values has dimension q, this gives
w≥h+1+q. Also w≥5 since the moments against 1,Y,Y²,Y³ vanish and
the Vandermonde columns at up to four distinct points are independent
over E. Hence h≥3. The case h=5 requires q=1 and w=7, impossible as
a constant nonzero value on an odd number of positions cannot sum to zero.
Passing to the support span lowers both degree bounds by 5−h by factoring
the complementary affine indicators.

* **Three-flat.** On h=3 the function Fᵢ is affine and Y³Fᵢ has degree
  at most two. Therefore Fᵢ=a+bY+cY² there. Indeed 1,Y,Y²,Y⁴ are a basis
  of the affine functions by root counting, and only Y⁴ produces the
  cubic Y⁷ in the product. The square-free products of Y,Y²,Y⁴ are a
  basis on the flat by the same argument. There are one or two holes,
  and the linear part L(u)=bu+cu² on Vᵢ has rank three or two respectively.
* **Scalar six.** At h=4 and w=6 the value is constant nonzero on the
  six positions, by the rank inequality.
* **Two planes.** At h=4 and w=7 the output rank is two. Each nonzero
  binary projection on this output space has even weight at least four,
  by the affine moment equations. Their weights sum to 14 as each point
  contributes twice. Thus the weights are 4,4,6. Each four-set sums to
  zero in the affine coordinates and so is a two-plane. The two four-sets
  meet at one point and their directions Pᵢ,Qᵢ are disjoint. Consequently
  Fᵢ is a sum of their two indicators with independent amplitudes αᵢ,βᵢ.
  The value at the intersection is αᵢ+βᵢ.

For a tensor in E⊗U, its two binary image spaces are in E and U, obtained
by applying arbitrary linear functionals on the other factor. Their
common dimension is its matrix rank. For any ℓ nonconstant on the
support, Aᵢ(ℓ) has rank one or two. The U-image is contained in Vᵢ.
Rank one always supplies a half of the cut with precisely two supported
points having the same value. To see all of this, consider the shapes.

* On a three-flat, choose a basis p,q of Vᵢ∩ker ℓ. Then Aᵢ(ℓ) is
  L(p)q+L(q)p by expansion on that half. The restriction of L has
  rank at least one. Rank one puts the two holes on the same half,
  whose two remaining values agree.
* For a scalar six the halves have nonzero even sizes, so one is a pair,
  giving a nonzero tensor of rank one.
* For two planes the rank counts the planes on which ℓ varies by the
  two-plane formula, disjoint directions and independent amplitudes.
  When it varies on just one, choose the half avoiding the other.

Conversely Aᵢ(ℓ)=0 and Bᵢ(ℓ)=0 if ℓ annihilates Vᵢ, by the vanishing
sums. The calculations above show that Aᵢ(ℓ)=0 by itself already
implies this annihilation on a short slice. The span of the E-images
of all Aᵢ(ℓ) on a three-flat equals L(Vᵢ), since every direction
belongs to some two-dimensional kernel there and the two basis values
are recovered by contractions. On two planes it equals ⟨αᵢ,βᵢ⟩.

## A rank-one match would identify the same pair

Any two Vᵢ sum to U. Otherwise a common nonzero annihilator kills the
two moment maps A and hence the third A, so all three supports lie in
three translates of a common four-space. These span at most six dimensions.

Fix a nonzero ℓ annihilating Vₓ. It varies on each of the two other
supports. Then Aᵧ(ℓ)=A_z(ℓ)≠0 and Bᵧ(ℓ)=B_z(ℓ). Rank one would give
two constant pairs. Equality of their nonzero simple tensors identifies
both the amplitude α and the difference d≠0 because the only nonzero
binary scalar is one. The cube moment then identifies their actual
unordered pair in E. Indeed

    t³+(t+d)³ = d t² + d² t + d³

takes the same value at t and t' only when t+t' is zero or d.
Different slices cannot share a point. Hence **every such match has
rank two**. This reasoning works in any order of the labels.

In particular there is no scalar six. At most one label has a three-flat,
since the common U-image for two three-flats would have dimension two
inside their one-dimensional intersection. The other two labels are
two-plane slices. Their amplitude spaces agree by the common rank-two
match at a normal to the third slice. Denote this binary two-space by D.
All A maps use D by additivity. Thus a third three-flat, if present,
has weight six, since seven would have rank-three linear part.

## Project the bivectors

Under the three nonzero binary projections on D, a two-plane slice gives
two bivectors of rank two on Pᵢ and Qᵢ and one of rank four with image
Vᵢ=Pᵢ⊕Qᵢ. A three-flat six gives three rank-two bivectors with images
inside Vᵢ, since each projection there is a nonconstant affine function
whose support is a two-plane. Every nonzero normal of any other label
must vary on **both** Pᵢ and Qᵢ by the rank-two match.

Recall that two distinct binary plane bivectors adding to a plane
bivector have planes meeting in a line, which also belongs to the sum
plane. Disjoint planes would give rank four by using a joined basis.
In the line case write the bivectors p∧q and p∧r with common p.
Their sum is p∧(q+r), and the three planes are exactly the three
planes through ⟨p⟩ in ⟨p,q,r⟩.

If one three-flat is present, choose a projection yielding rank two
on both two-plane slices. Such a projection exists since each excludes
only one. The plane on either of these labels must meet the three-flat
direction in a line by the preceding observation. But the two-dimensional
space of normals of that three-flat restricts injectively to the dual of
each external plane by the rank-two match, hence onto. This requires
trivial intersection, a contradiction.

All three labels must now be two-plane slices. A projection yielding
exactly one rank-four bivector is impossible. Its image would be the sum
of the other two plane directions and contain both, contradicting the
normal condition. There are three rank-four occurrences in total, so
all occur on the same projection. Use the other two projections to
name the directions Pᵢ and Qᵢ consistently on all labels.

The three Pᵢ are the three planes through a line in a three-space C,
and the Qᵢ give the same description in a three-space C'. We have
C+C'=U since any two Vᵢ span U. Thus C∩C' is a line. Also C∩Vᵢ=Pᵢ,
since otherwise Vᵢ contains C and hence another label's plane,
contradicting the normal condition. Likewise C'∩Vᵢ=Qᵢ. The Pᵢ cover C,
so C∩C' lies in some Pᵢ and therefore in Vᵢ. This puts the same line
in Qᵢ, contradicting Pᵢ∩Qᵢ=0.

## Scope and checks

It is essential to use B as well as A for the matched pairs. Matching
only a difference would allow distinct translates. The comparison uses
Y itself in the cube sums, even though the tensor coordinates u on
the slices have different origins. The missing half of a cut may be
chosen separately on the two labels because both full-slice moments
vanish. No classification of weight eight is used. For six label bits
this shows that at most 32 nonzero labels can have weight below eight,
since that set and its translate by any member are disjoint. This bound
alone does not exclude a total weight of 512.
