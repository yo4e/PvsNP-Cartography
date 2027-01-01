# Small affine spaces inside a larger field

Let E=GF(2^b) with b odd, b≥13. Fix an affine binary n-flat inside
E. Use the actual field point Y throughout. Let F have values in E,
binary degree ≤d, and deg(Y³F)≤d+1. Suppose |supp F|≤512 and the
binary span D of its **values** has dimension m≥5. The following are
the two imported implications, conditional on the earlier internal
arguments and their strict Kasami–Tokura input.

| n | d | some affine flat on which F vanishes |
|---:|---:|---:|
| 11 | 4 | dimension 6 |
| 10 | 3 | dimension 5 |

They require neither a zero pin on the small space nor a cap on its
univariate exponents. Each projection is a functional on D. Nonzero
functionals give nonzero words. Their total weight is 2^(m−1)|supp F|,
so a lightest one costs at most ⌊512·16/31⌋=264. In particular no
projection is selected by presuming that the values lie in a subfield
of size 1024 or 2048.

## Eleven dimensions

Under no empty six-flat the [short-line argument](../067-two-factors/short.md)
uses affine tests, degree drops, independent directions and the fact
that equality of t³+(t+u)³ for two t at fixed u≠0 identifies the same
unordered pair. This last fact follows by factoring the difference
as u(t+t′)(t+t′+u). The [k=2 bounds](../067-two-factors/slices.md)
also work over E. Hence the [projection argument](../068-projections/projection.md)
gives floors 6,20,47,104,222 on flats of dimensions 6 through 10.
The strict binary classification at order four in dimensions 10 and 11,
the incidence counts and correlation at 256 exclude w≤256. The
[character estimate](../068-projections/rank.md) excludes 260 and 264.
Divisibility by four on eleven variables leaves no w≤264.

For clarity, the upper bound in that estimate increases with s=|supp F|
up to 512. Its s-dependent numerator is
s(2048−s)−5w(2048−s), whose derivative is positive there.
The rational gaps at w=260,264 are 165527091/163676500 and
476825/32055804 respectively. This argument ends before the
eleven-bit Frobenius census. Using that census on an affine
eleven-flat of a larger field would be unjustified.

## Ten dimensions and the field-size check

The [six-flat bound](../068-projections/six.md) needs a specific
adaptation. For the map β from the binary exterior square of a
four-direction U to E with β(u∧v)=uv²+u²v, its binary kernel has
dimension at most one. Indeed, no nonzero simple bivector is killed.
Two independent kernel vectors p,q would give Pfaffian one on p,q
and p+q in a binary basis. Thus p+ωq has Pfaffian 1+ω+ω²=0 for
ω of order three in GF(4), making it nonzero and simple over GF(4).

Work inside GF(2^(2b)). Since b is odd, 1 and ω are independent
over E, so any independent binary directions in E stay independent
over GF(4). Put τ(x)=x^(2^(b+1)). This map squares E, fixes GF(4)
and has fixed field precisely GF(4) since gcd(b+1,2b)=2.
Consequently the extended map is uτ(v)+vτ(u), which cannot vanish
on a pair independent over GF(4), by division. This gives the
contradiction. In particular b=13 uses the fourteenth Frobenius
iterate. Keeping the twelfth iterate from b=11 would not square E.

The remaining six-flat cases use the contractions of 067, the
linear representation from [its hyperplane calculation](../067-two-factors/ten.md)
and ordinary root counts. For that representation only the initial
decomposition and the change making the entries zero on an empty
flat are needed. They follow by extending the independent linear
parts of Y,Y² to a basis over E and comparing the quadratic tops
on the four-flat. No weighted moment tests or normalization of the
ambient ten-space are needed.

Now assume no empty five-flat. The [flat bounds](../069-ten-space/seven.md)
give 6,20,48,105,222 on dimensions 5 through 9. The
[projection cuts](../069-ten-space/cuts.md) operate on binary
variables alone. Their ten-bit totals below twice minimum are
517,534,536,513 for the four quadratic cases and 546 for the XOR.
The corresponding nine-bit totals are 248,251,244,225 and 259.
Divisibility by eight for a cubic on ten bits, the four-piece test
and character argument leave a minimum of 256 confined to one
nine-flat.

On the [marked half](../069-ten-space/balanced.md), the additional
k=3,4 bounds use the [quadratic gap](../067-two-factors/quadratic.md)
and the same restriction and factoring rules. The scalar extension
in the exterior calculation is to E. Independence of Y,Y² on
directions uses the ordinary root count. The resulting nonconstant
affine amplitude has slope u↦eu+fu² on a nine-direction, of binary
rank ≥8 in E. Its image need not be all of E. The
[opposite half](../069-ten-space/opposite.md) uses the kernel of
the chosen projection on D of dimension k₀=m−1≥8. Its bad-functional
bound 16+2^(k₀−8)<2^(k₀−3) persists with no upper bound on k₀.
The common quadratic cover on ten bits supplies an empty five-flat.

The [strict spectrum input](../069-ten-space/source-audit.md)
applies only to the indicated scalar restrictions, never at twice
minimum. Neither the injectivity of the six label moments nor
genericity of a four-direction is required. These dependency checks
do not independently certify the earlier proofs.
