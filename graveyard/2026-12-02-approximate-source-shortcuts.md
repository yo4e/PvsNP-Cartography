# Failed shortcuts around approximate source assignments

December 2, 2026 JST. Expedition 051; fresh nightly approval.

## 1. A sparse isolated pin as a universal converse counterexample

**Attraction.** Force a unique satisfying word that differs from a constant
at a single assignment site, while keeping a constant-degree approximation.
Combine that tiny error with code rigidity to contradict a polynomial loss.

**Failure.** The actual source has only polynomially many clause types and
fixed-XOR injective reads on the free coordinates. A nonzero violation of a
degree-d source function has minimum support, and each disagreement can
cover at most three violations of one type. Consequently positive error
is at least `2^(-min(t(d),ell1))/(3J)`, `t(d)=max(0,3d-2)`.
A putative singleton pin needs an exponentially larger type domain,
higher degree, or a source construction paying for its other assignment
cells. It cannot be inserted while retaining the stated source shape.

**Salvage.** A growing-degree source family may still be relevant, but
every satisfying witness and every low-degree root must be covered. No
all-proof refutation was obtained from the isolated-pin idea.

## 2. Repair the wrong A root only by changing the quotient

**Attraction.** Set `B=Q_A/Z_H` off H to cancel the outer residual, then
hope the old canonical-quotient failure disappears.

**Failure.** Although the outer check improves, every B continuation of
an admissible nonsatisfying A root retains a failure floor through the
B RS test and actual clause charging. The reciprocal word is a constant
distance from the B code under the source margin. Noncanonical B values,
auxiliaries and gate lies do not remove this fixed-A obstruction.

**Salvage.** Change A too. The fixed-root theorem is not a theorem about
the minimum over all roots and must not be advertised as one.

## 3. Blame full-field inversion for a growing degree cost

**Attraction.** A field reciprocal can have large Boolean degree, so the
off-H repair appears to fail the degree budget immediately.

**Failure.** The input is the linear vanisher Z_H, whose image has only
`a_A` binary dimensions. An arbitrary function on that image has degree
at most a_A. The inverse can therefore be cheap while the resulting B
word is far from its RS code. Proximity is the obstruction established
here. The stronger guess `a_A-1` is not justified: the image can be a
binary subspace that is not a subfield.

## 4. Mistake a valid derivative bound for an optimum

**Attraction.** The integer expression `ceil((N-K+1)/2^(D+1))` has a clean
form and comes from a code distance, suggesting exact nearest distance.

**Counterexample to optimality by that argument alone.** For GF(8),
RS(<4), and D=1, the bound is 2. Every one of the 3,584 nonaffine
codewords has nearest vectorial affine distance 4. The finite checker
exhausts all affine candidates modulo an explicitly verified isometry.
The theorem states a lower bound; no universal sharpness is claimed.

Dropping translation closure is worse: the binary linear code
`{0,1+delta_0}` on at least eight points has distance N-1, but its
high-degree nonzero word is only one error from the constant one.

## 5. Extend the Boolean cancellation outside its domain

**Attraction.** Replace every 3d in the preceding compiler's honest-degree
bound by the new 3d-2 source residual bound.

**Failure.** The identity uses `f^2=f` for Boolean literal values. The
canonical A interpolant is generally field-valued off H0, and different
full-proof rows are not translates of one common polynomial. The exact
050 upper bound Phi(d) and the generic full-clause bound 3D stay intact.

## 6. Inflate the exact regime into a robust-converse solution

**Failure.** Below the source threshold the candidate is already
satisfying. This constructs a zero-failure proof but does not bridge
positive errors above that threshold. A trivial proof plus a minimum-
support argument incurs a factor exponential in d. At the counting
scale `d=Theta(k/log k)` that is not polynomial in k. The intermediate
regime and the overall all-A converse remain open in Issue #40.
