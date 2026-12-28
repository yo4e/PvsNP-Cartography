# The two remaining cuts

Take r≥2 in the [minimal-span model](reduction.md). By
[the empty-flat argument](deep-cuts.md) and full span, the
least codimension j of an empty flat in H is two or three.
Label the parallel slices by j bits with the empty slice at
zero. Each other slice is nonempty and adjoining the empty one
makes a cut of codimension c=j−1 in H. It has exactly the same
support as that one nonempty slice. Extend its c equations to E.
Since R vanishes off H, its supported positions remain unchanged.

## Why a small slice cannot have a hole

Set d=m−1−c, K=2^d=N/2^j. On the extended cut P=(R,YR)
has degree ≤s+2 on b−c bits, so the gap parameter is
k=(b−c)−(s+2)=d−1≥3. The same parameter holds on the slice
by factoring, or by dropping the top degree on all parallel
slices. By [065](../065-slice-gap/gap.md), weight <5K/4
requires R=u+vY on a d-flat, zero elsewhere in the cut.
Call these labels good.

The [moment formula](../063-flat-flag/transport.md) gives

    Σ_{Y∈E} Y^q R(Y)=0   if   a wt₂(q)−v₂(q+1)<a(m−2),
    0≤q≤2^b−2.

Multiply Y^(2^d−1) by the cut indicator, a product of c affine
tests. Each monomial adds at most c single bits to the initial
run of d ones, since Frobenius powers span the linear tests.
For repeated high bits fold 2^b to 1 using Y^(2^b)=Y. A cyclic
carry consumes one bit, decreasing the initial trailing run by
at most one per carry. In detail, reducing a run of length d to
length t<d requires a carry out of each position t through d−1,
since after the carry out of t the next bit has both an original
and an incoming token. Thus a final index of weight m−1 has a
run of at least d>a, and weight m−2 has a run of at least
d−1>0. Smaller weights qualify automatically. All indices are
positive and have weight ≤m−1<b. The indicated product therefore
sums to zero against R.

On the d-flat the sum of Y^(2^d) vanishes by linearity and d≥2.
The sum of Y^(2^d−1) is nonzero. In a binary basis of directions
it is the determinant of their powers 1,2,…,2^(d−1), by extracting
the full product in d bits. Singularity would give a nonzero
linearized polynomial of degree ≤2^(d−1) vanishing on all 2^d
directions. Hence u=0. The d-flat misses zero by the pin, so all
K points are present and lie in the original slice. On it R=vY.

## Two label bits

Here k=m−3≥4. Without a good label, the
[improved gap](gap.md) costs at least 3·11K/8>4K=N.
For a good label its union with the empty label is a hyperplane
of H missing the pin. Translate the marked d-flat parallel into
the opposite half of H. Its union with its translate is a
(d+1)-flat of dimension m−1, of codimension r+1 in H. Add vY
times its indicator, a free change. This clears all K positions
from the first half and adds at most K on the other. The new
support is in a proper hyperplane, contradicting minimality.

## Three label bits

Here k=m−4≥3 and K=N/8. By the
[no-line argument](deep-cuts.md#no-line-consists-of-good-labels),
at most four labels are good. If m≥8 then k≥4, so the seven
nonzero labels together cost at least

    4K + 3·11K/8 > 8K.

It remains to check m=7, a=3, K=16. If at most two labels are good,
the other five or more cost at least 20 each, giving at least
2·16+5·20=132. Otherwise choose three distinct good labels.
Their three pairwise sums are distinct and non-good. Each sum
label either has weight ≥2(K−1)=30 or spans its full slice
by the proof of the no-line argument. In the latter case its
dimension is h−3=r+4≥6 with gap parameter three, so it costs
at least 22 by the [improved gap](gap.md). The total is at
least 4·16+3·22=130, again exceeding 128.

This finishes the exclusion at every r≥2. The proof used only
the pair, the pin, the weighted cap and the original support
budget. No flag was assumed or constructed.
