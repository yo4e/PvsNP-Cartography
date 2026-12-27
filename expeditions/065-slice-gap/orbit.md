# A sharp orbit restriction on eight-space supports

**Finite exclusion.** Take a=3, b=9, precision s=2, an E-valued
residual R, R(0)=1 and inverse cap 11. Let H be an eight-space
containing the support in E=GF(512). Scale the input to normalize
H to the absolute trace kernel. Indeed every binary hyperplane is
of this form after scaling, since the nonzero trace functional
satisfies Tr(1)=1 and its nonzero scalar translates are distinct.
Scaling preserves the exponent cap and pin.

Inside H, squaring has 28 orbits of length nine, one of length
three and the fixed point zero. Call an orbit empty if R vanishes
on every point of it. For this normalization the following hold.

* If at least six length-nine orbits are empty then **|supp R|≥176**.
  Equality occurs, allowing arbitrary field coefficients.
* Among supports stable under squaring the minimum is **181**.

The census alone leaves supports meeting at least 23 of the 28
length-nine orbits unresolved. The [separate argument](seven.md)
excludes all supports of weight at most 128 inside H. The sharper
176 and 181 here apply only to the stated orbit restrictions.

## Orbit census

Use the [064 monomial basis](../064-erasure-curve/space.md) on
H, ordered by increasing positive exponent with the constant last.
A requirement R(y)=0 gives a row of 51 field entries. Eliminate
in that order. A pivot at the last entry means incompatibility with
the pin. Otherwise set the last coordinate equal to 1 and use the
remaining free entries as parameters. The affine solution dimension
over E is 50 minus the number of pivots.

Of the 376,740 possible choices of six empty length-nine orbits, the
following counts are compatible with the pin. These count choices
of orbits, so a word with more empty orbits occurs in multiple tests.

| Free field entries | Choices |
|---:|---:|
| 0 | 13,058 |
| 1 | 4,984 |
| 2 | 358 |
| 3 | 671 |
| 4 | 23 |
| ≥5 | 0 |

Extend each compatible prefix in increasing orbit order. Eight choices
of eight empty length-nine orbits are possible, one still compatible
with the empty triple, and no nine are possible. Thus any stable
support has at most 75 zeros in H. For attainment start with the
compatible eight and triple. If needed, sum the nine conjugates
under R(Y) ↦ R(Y^(2⁸))². This permutes and squares the values, retains
the cap by squaring coefficients in the H basis, keeps the complete
zeros, and keeps the pin because nine is odd. The sum is equivariant
and therefore has stable support. No other complete orbit can vanish.

## Optimizing the remaining rows exactly

For each compatible six-set use its affine parametrization to turn
all 255 nonzero inputs of H into affine zero equations in d≤4 free
field entries. The objective is the number of simultaneous zeros.
There is no restriction on which extra inputs vanish.

The decision threshold is initially 80, the score encountered in a
preliminary run. The checker requires a reconstructed word attaining
that score or better. It raises the threshold to one more than the
best score found, so lower bounds below the current threshold do not
affect the result. The recursion returns a score attained or exceeded
by the returned parameters, and the exact maximum if that maximum
meets the requested threshold.

Drop constant rows, counting all constant-zero rows as fixed hits.
If even all remaining rows do not suffice, prune. For d=1 count
the unique root of each nonconstant row in 512 bins. For d≥2 let
t be the remaining hits needed, raised to at least one when looking
for an improvement on the fixed hits. Partition the nonconstant rows
into

    g=max(1, floor((t−1)/(d−1)))

nearly equal groups. A solution attaining t must satisfy at least
min(d,t) equations within a single group. For t≥d this follows
from g(d−1)<t, and for t<d there is just one group. Try each such
subset in each group. Reject inconsistent subsets. Full rank gives
a point to score directly. Smaller rank leaves strictly fewer free
coordinates, since each selected row was nonconstant. Reduce **all**
remaining equations, including the selected ones, and recurse.
A rise in the threshold does not invalidate the earlier group cover.
The maximum number of zeros found is 80 out of 256.

## Replay and limitations

Use the field polynomial X⁹+X⁴+1, coefficient bits low first.
The [C++ census](orbit.cpp) checks that all nonzero residues are
units. The [row and coefficient witness](orbit.txt) gives the
nonzero terms on H. The [separate evaluation](orbit_check.py)
tests a full multiplicative cycle, evaluates the word on H, extends
it by zero, and checks every canonical coefficient against the original
cap. Its [output](orbit_check.json) also records the six empty orbits.
The witness verifies attainment. The exhaustive part of the bound
still relies on the census and the 064 reduction.

    g++ -std=c++20 -O3 -Wall -Wextra -Werror orbit.cpp -o /tmp/orbit65
    /tmp/orbit65 > /tmp/orbit65.txt
    cmp orbit.txt /tmp/orbit65.txt
    python3 -B orbit_check.py > /tmp/orbit65-check.json
    cmp orbit_check.json /tmp/orbit65-check.json
