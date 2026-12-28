# The even top term at the next undecided split

Take a≥3, s≥2 even, m=2a+3, b=m+s, L=a(s+2).
By the [two bounds](conclusion.md) there is a single degree
between the lower and upper endpoints. Here is a restriction on
any inverse residual R meeting the budget at cost ≤L.

## Change the parameter on the seed field

Keep E, the pin and the budget fixed. For each active positive
exponent e write w=wt₂(e), v=v₂(e). Then

    aw+v ≤ a(s+2)+1,    w≤s+2.

Put a′=a+1. If w≤s+1, adding w gives a′w+v≤a′(s+2).
At w=s+2 the only permitted v are 0 and 1. The former still
gives a′w+v≤a′(s+2). If the latter never occurs, this same
residual would meet the excluded cost cap at m=2a′+1, s even,
contradicting the [first-split lower bound](conclusion.md).
Only the seed polynomial transfers. The ambient field in the
new norm problem has changed.

Thus at least one active exponent satisfies

    wt₂(e)=s+2,    e≡2 (mod 4).

Its successor has weight s+3. No exponent wraps in multiplying
by Y, and distinct exponents have distinct successors. Hence
deg R=s+2 and **deg(YR)=s+3**. In particular the lower-bound
argument for the preceding split cannot be invoked directly.

For a Boolean R every rotation is active. A top exponent can
have no two circularly consecutive zeros, since a rotation would
have v≥2. There are 2a+1 zeros and s+2 ones. Thus for even
s≤2a−2 a Boolean R cannot attain L. This reasoning alone says
nothing about existence in the complementary range. A separate
Boolean flag can still accompany a field-valued residual.

## An eleven-bit test case

At a=3, s=2, b=11 at least one of the binomial(9,3)=84
exponents with a fixed final 10 and three further ones must
survive at cost 12. R must be field-valued beyond the two
binary constants. At most 512 positions including zero are
available. In any such witness the span has dimension at
least ten by the [fixed-space bound](../058-weighted-norm/spectrum.md)
since the nine-flat costs 14. Separate spans ten and eleven.

There is a direct cost-13 control. In the field with modulus
X¹¹+X²+1 use R=1 exactly when the constant coordinate of Y
is zero and Tr(Y³³)=0. Use R as flag. [eleven.py](eleven.py)
checks the full cycle, evaluates both tests, sums every positive
canonical coefficient by complementary moments, evaluates the
recovered polynomial at every nonzero point, and checks the
binary degree by a multilinear transform. The constant is one.
The [output](eleven.json) gives 496 positions including zero,
degree three and 121 active positive exponents. Only 1120, 1184,
1312 and 1568 reach cost 13. The joint degree is 13 as well.

The next question is whether a nonbinary residual meeting 12
exists. Track the degree-five part of YR produced by the 84
possible exponents when restricting to a ten-space. A negative
answer for the inverse would also decide the joint problem. A
positive answer would still require checking the flag and the
union budget separately.
