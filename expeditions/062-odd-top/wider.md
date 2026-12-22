# Moving the norm split while keeping the seed field

An additional consequence for seed degree at most s+1. These are
internal deductions, novelty unknown. The unrestricted lower bound
of 061 need not match the constructions in this wider range.

Let a≥2, s≥2, b=s+2r−1 and r≥a+1. Thus m=b−s is odd, and write

    L=as+2r−2,       J=L−(r−a)=a(s+1)+r−2.

The following statements concern the inverse and the joint minimum
among seeds of binary degree at most s+1.

* For odd s the minimum is **max(J,L−a+1)** when a+1≤r≤2a.
  For all r≥a+1 the same expression is an upper bound.
* For even s the minimum is at least J+1 for all r≥a+1.
  A flat always gives L. The bounds coincide at r=a+1.

To prove this, an improvement below L must be Boolean by 061,
and its leading exponent has s initial ones and one extra bit.
Its two cyclic gaps contain 2r−2 zeros in total. The larger gap
is at least r−1, giving cost at least J. A degree-s leading
exponent already costs L. These observations also rule out a
smaller cost for a joint pair.

Now suppose a Boolean candidate costs at most J at outer degree a.
Keep the function on the seed field E fixed but change the outer
degree to a′=r−1, which is at least a. The positive exponents
have weight at most s+1, hence the new cost is at most

    J+(r−1−a)(s+1) = (r−1)(s+2)−1.

The pin and the support are unchanged. We are at exactly the boundary
in [parity.md](parity.md) for a′. No transfer of a non-Boolean output
between different ambient fields is used. Even s is impossible.
For odd s this forces support in a 2r-space K. In fact the exponent
2^b−2^(2r) is then active in R. Its coefficient is the moment of
order 2^(2r)−1, equal to the linear coefficient of the monic
vanisher T of K. Indeed write T(X)=∑ᵢ tᵢ X^(2^i). The sum of the polynomial
T(X)/X over S equals this moment plus the lower moments at
indices 2^i−1 for 0≤i<2r weighted by tᵢ. Those
moments all vanish. For i<2r−1 their indices are below the first
active moment, and for i=2r−1 the leading-exponent test excludes
it. The polynomial T(X)/X at zero equals T′(0)≠0. Hence the
original cost is at least a(s−1)+2r−1=L−a+1.

For odd s choose the paired map and Q from [scalar.md](scalar.md)
at a′=r−1. Apply that proof's cost computation at the original a.
The unmodified indicator terms cost at most a(s−1)+2r−1=L−a+1.
Each Q term has low bit at most r−1. After p carries the cost
is at most a(s+1−p)+r−1+p−1≤J. The flag costs at most a(s+1),
which fits. This gives the stated upper bound for all r.

When r≤2a−1 the larger cost is J, matching the first lower bound.
When r=2a the upper bound is J+1 and attaining J would force
the active exponent just exhibited, itself costing J+1. This
proves equality also there. For larger r the same argument only
rules out J. No equality is inferred in that remaining interval.
