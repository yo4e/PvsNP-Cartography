# The flag at exactly twice minimum

Use a≥3 and even s≥2, b=s+m, m=2a+1, N=2^m. Assume a
[feasible pair at the lower cap](orientation.md) has a Boolean
flag Q with support S of size N. Thus supp R⊆S. We show that
a large affine span forces an exposed minimum slice, which can be
removed while keeping the pin. Only **strict** low-weight
classification is used in this step.

## Find a slice of size N/4

Let H be the affine span of S, of dimension h. It contains zero.
For h≤m+2 the [cubic endpoint](flags.md) excludes the flag,
by embedding H into an (m+2)-space if necessary. Thus suppose
h≥m+3. On H the degree of Q is at most r=h−m+1 by factoring
the indicator of H. A nonempty hyperplane slice of S has size
at least N/4. If it has fewer than 3N/8 positions it is an
(m−2)-flat of size N/4 by the [strict classification](source-audit.md)
at order r on h−1 bits.

Choose the difference v of any two distinct members of S. Then
t=|S∩(S+v)|>0. If t=N, S is periodic, already impossible by
[062](../062-odd-top/geometry.md). On H modulo the line of v
the derivative D=ΔᵥQ has degree at most r−1 and weight N−t.
Each one of D has one lift in S. All other points of S belong to
double fibers, accounting for t points. The minimum at this
order is N/2, so D is in the **strict** interval.

* If t=N/2, D marks an (m−1)-flat. Its preimage C has dimension
  m and contains at least N/2 points of S. Among cuts missing C,
  each point outside C occurs in a fraction 2^(c−1)/(2^c−1)
  with c=h−m≥3. The average is at most 2N/7 < 3N/8. Each cut
  meets S by full span. This gives the desired slice.
* Otherwise strict classification gives t≤N/4. If supp D fails
  to span the quotient, a cut avoiding its lifted span meets S
  in at most t positions and is nonempty. In particular this
  handles the quadratic family, whose lifted containing space
  has dimension at most m+2.
* The remaining case is the symmetric difference of two
  (m−1)-flats spanning the quotient, with intersection dimension
  m−1−l, l≥3, and t=N/2^l≤N/8. In coordinates i,j,w of lengths
  l,l,m−1−l in the quotient, D marks exactly the points with
  one of i,j zero and the other nonzero. At most t points of S
  lie over bins where both i,j are nonzero. For any two binary
  linear forms λ,μ the word λ(i)μ(j)Q on H has degree at most
  r+2, so a nonempty support has size at least N/8. Thus each
  mask selecting any such point must select all of them. Two
  distinct nonzero bins can be separated by these masks. Hence
  at most one such bin occurs. Choose nonzero λ killing its i
  if needed. The cut λ(i)=1 now sees only single fibers with
  j=0, precisely 2^(l−1)·2^(m−1−l)=N/4 points.

## Remove the slice

Let A be the exposed flat S∩C₁ in the cut found above. Extend
C₁ to an ambient hyperplane, without changing its intersection
with S. By the [hyperplane observation](flags.md#a-hyperplane-observation),
R on the cut is zero or dY on an (m−2)-flat meeting A in at least
N/4−1 points. Distinct such flats meet in at most N/8, so in the
nonempty case the flat is A. Take d=0 for the empty case.
The cut cannot contain zero by the pin.

Replace R by R+dYQ. This preserves the cap and pin and leaves
support inside S₁=S∖A. In the other half choose a parallel
translate A′ of A meeting S₁ and missing zero. This is possible
since |S₁|=3N/4 meets at least three such translates. Replace
Q by Q+1_{A∪A′}. The union A∪A′ is an (m−1)-flat in E, so
the added word has degree s+1. The new flag stays pinned.
The **joint** support is contained in S₁∪A′, of size at most
N−1 since the translate meets S₁. This contradicts [the strict
case](strict.md). The proof never applies the strict classification
to the original endpoint.
