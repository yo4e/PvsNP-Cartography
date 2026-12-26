# Direct reconstruction on seed points

[check.py](check.py) uses polynomial coordinates over the binary field,
constant bit first. Its input modulus includes the leading term. It
rejects a reducible degree-b modulus by taking the gcd with X^(2^j)+X
for each 1≤j≤⌊b/2⌋. A reducible polynomial has an irreducible factor
in that degree range, and each such degree-j factor divides X^(2^j)+X.
The script constructs T by multiplying the four linear factors. For
five erasures it checks the supplied c,d and all three nonzero roots
against those factors and the parametrization. The four-erasure table
uses W=span(z,z²). The label h has lift y in that table and lift
u+z=x² in the five-erasure table.

The script builds the 64 seed positions in H by subset sums and checks
all 16 fibers. On the nine labels it expands e₁,e₂,e₃ by subset
products and divides by the product of the eight differences. It
checks both coefficient functions on all of K by binary subset
transforms after zero extension. Given the four erasing choices
at σ,i,i+p,k, take

    B(k+q)=B(σ)+B(k),
    B(0)=0, B(p)=B(k), B(q)=B(i), B(h)=B(i+p)+B(k).

For five erasures the partner at k+q must also agree with its prescribed
root. The script then adds a common shift to the last four B values.
At each nonzero flag point r precisely one shift erases it, namely
B(T(r))+A(T(r))/r. Choose the most frequent shift among these 15,
breaking ties in favor of an erasure in W and then the least integer.
This minimizes residual size for these fixed outside choices and
parameters. It does not change the union.

For each resulting pair, the script tests the pin, actual erasures,
complete-fiber error count, and seed power sums. With t trailing ones
and ℓ further set bits, a forbidden inverse moment has t+2ℓ<6.
Enumerate t=0 through 5, leave the next bit zero, then select every
permitted subset of higher positions. These are b² tests, including
j=0. For the flag test every weight through three and witness equality
at weight four with j=15. No evaluation on a full ambient cube is
needed. The degree inference uses the weighted spectrum from 058.

A direct check on the top inverse coefficient is useful. In the
[063 fiber series](../063-flat-flag/discovery.md), the fiber sum at
j=27 has leading term d z⁶ and all other powers are below six.
At j=28 the sum is affine because 28 has weight three. Consequently
M₂₇=d/A(0) by m₆=1, the five lower positive moment zeros and m₀=0,
and the affine checks on B. The complementary exponent 2^b−28 has
weight b−4 and valuation two, giving cost 2b−7.

* [Four erasures](four.json) from [points.json](points.json) cover
  b=7 through 24. Union size is 32 throughout. Residual size is 31
  at b=7 and 32 elsewhere. There are 4,809 forbidden inverse checks.
* [Five erasures](five.json) from the finite entries of
  [cover.json](cover.json) cover b=7 through 33. Union size is 31
  throughout. Residual size is 29 at b=7,9 and 30 elsewhere.
  Every chosen shift erases a point in W. There are 12,438 forbidden
  inverse checks.

Run `python3 -B check.py points.json` and `python3 -B check.py cover.json`,
also with `-O`, and compare stdout to the two linked outputs. These
finite checks are independent of the argument for large b. For
negative controls, changing y=53 to 52 in the first four-erasure row
breaks the elementary coefficient test. Changing the third root from
108 to 109 in the first five-erasure row breaks the root check.
Changing either first modulus from 131 to 129 fails irreducibility.
