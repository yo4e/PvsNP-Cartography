# Which flags work at b=7?

Internal written deductions. The classification used below is cited in
[source-audit.md](source-audit.md). Consider the pinned complete-cover
problem at a=s=2, b=7. Average first as in [058](../058-weighted-norm/spectrum.md).
The Boolean flag averages to Q(N(x)) with Q(0)=1. For each positive
exponent composition with the norm duplicates its seven-bit expansion.
Thus flag degree ≤7 implies deg Q≤3. Apply an E-linear projection fixing
1 to the averaged seed output if necessary. This preserves every
required success and the coefficient cap. All supports below are on E,
include zero and may be proper subsets of the charged cover.

For a joint degree-seven pair with union size ≤32, **the averaged flag
must mark a linear four-space**. This is necessary and examples exist.
It does not assert feasibility for each particular four-space.

Write Y for the field argument and R=1+G for the seed residual. Use
the [moment list](discovery.md#a-sufficient-moment-list-for-a), or derive
it by taking j=127−e in 2 wt(e)+v₂(e)≤8. In particular

* R and YR have binary degree ≤4. Every quartic exponent of R is odd.
* Σ R(Y)Y⁷L(Y)=0 for every affine L. The powers 7,8,9,11,15,23,39,71
  all occur in the tests, and the seven Frobenius powers span all
  binary linear forms over E.
* Adding YB with deg B≤3 preserves the cap and pin by [062](../062-odd-top/geometry.md).
  A cover of size ≤32 with any nonzero period cannot contain the
  support of a pinned residual meeting the cap, by the same reference.
  The period obstruction concerns a cover of the **inverse**, even
  when a different flag is supplied.

## Small slices

On an affine hyperplane of the seven-bit input, suppose the nonzero
positions of R number t with 1≤t≤8. List the t nonzero binary columns
(R(y),yR(y)) in 14 coordinates. All are distinct, since their ratio
recovers y. Their binary rank is at least ceil(log₂(t+1)). If the
positions have affine dimension h, the restricted affine tests have
rank h+1. They annihilate every row of those columns, since on six
bits the product has degree at most five. Consequently

    ceil(log₂(t+1)) + h + 1 ≤ t,    h ≥ ceil(log₂ t).

Only t=7,8 and h=3 remain. Factoring three affine indicators on that
hyperplane shows that on this 3-flat D both functions are affine.
For directions p,q of D the mixed difference of YR gives p L(q)=q L(p)
where L is the linear part of R. Thus R=c+dY on D. The hyperplane
indicator is an affine test in the second bullet. On D the sum of
Y⁸ vanishes, while the sum of Y⁷ is the nonzero determinant of the
three direction basis elements raised to powers 1,2,4. This follows
by extracting the full cubic coefficient, and a singular matrix
would give a nonzero linearized polynomial of degree at most four
with eight roots. Therefore c=0. In particular **a hyperplane through
the pin cannot have weight ≤8**, and a nonempty such small slice
away from zero has exactly eight points with R=dY. This is the
small-slice lemma used in [flag24.md](flag24.md).

## Exhaust the flag weights

Below 32 the strict low-weight classification for RM(3,7) gives
weights 16,24,28. In the common-factor form the six-bit quadratic
has polar rank 2,4,6 respectively. In the two-product form the two
4-flats intersect along a line, giving weight 28. The weight-16 case
is precisely a 4-flat, linear by the pin.

* [Weight 24](flag24.md) is impossible even with eight extra points.
* [Weight 28 in a six-space](flag28.md) is impossible even with four
  extra points. See also the [direct matrix test](flag28.cpp).
* For weight 28 given by the symmetric difference of two 4-flats,
  translate their common line to pass through the coordinate origin
  for this paragraph only. Write coordinates (i,j,t) of lengths 3,3,1
  so the flats are i=0 and j=0. The entries of i⊗j are quadratic
  tests vanishing on both. Across the n≤4 points of supp R outside
  their union the columns i⊗j are nonzero. Their row space is
  orthogonal to the rows of the distinct nonzero pair columns above.
  If n>0 their rank is at most n−ceil(log₂(n+1)). For n≤3 this is
  zero, impossible. For n=4 rank at most one forces all i⊗j equal.
  Over the binary field the nonzero factors are determined by their
  product, leaving only two possible t values. So no points lie
  outside the union. That union has size 30 and a common period,
  contradicting the period obstruction. These affine test coordinates
  do not move the field pin or the spectral condition.
* At weight 32 the flag exhausts the allowance. A periodic support
  fails immediately. [The aperiodic case](flag32.md) forces an
  affine multiple of the flag itself, again impossible by 062.
  [A direct check](flag32.py) tests the representative's geometry.
  No strict low-weight theorem has been used at equality.

## Reduce the surviving four-space case

Let U be the flag space. Among the seven nonzero linear forms on E/U
consider the seven slices where the form takes value one. Each point
outside U occurs four times, so the total is at most 64. Some slice
has size ≤8. Otherwise there must be six nines and one ten, since
the total is divisible by four. But for a nonzero bin i in E/U, adding
the four counts with form value one at i gives twice the total
outside U plus twice the size of bin i, an even number. Pick i on
the ten-point slice to get an odd number.

If this slice is empty the residual already lies in a six-space H
containing U. Otherwise subtract dY times the indicator of a 4-flat
made from the slice's 3-flat and a parallel translate inside H,
the complementary hyperplane. This is free. It erases eight points
and adds at most eight, preserving the union budget with U. It can
also leave the pin unchanged when the translate passes through zero.
This gives existence in H, without claiming that every original R
lies there.

The three other U-cosets inside H have sizes n₁,n₂,n₃ on supp R.
Every pair sums to ≥9. Otherwise extend the cut selecting the two
cosets to the ambient field and apply the same erasure inside H,
leaving a pinned residual on a 5-flat. This violates the period test.
Each coset has zero total pair column, since both restrictions have
degree ≤3 on four bits. Hence none have size one or two. An empty
coset would require at least 18 outside points. Sorting and using
the total ≤16 leaves precisely the following numerical possibilities.

    (3,6,6), (3,6,7), (4,5,5), (4,5,6), (4,5,7), (4,6,6),
    (5,5,5), (5,5,6).

These are necessary tests, not sufficiency assertions. On each pair
of cosets the sums of (R,YR) times any affine test vanish by degree
on the five-dimensional slice. The Y⁷ moment also vanishes there
by extending the slice. Thus all three bins have the same vector
of first moments of the pair and the same Y⁷ moment. This motivates
[the split search](finite.md#matching-three-slices).
