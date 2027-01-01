# A support bound independent of the number of output bits

Take r≥3 and an affine n=r+9 dimensional space of field points Y
in a finite field E of characteristic two. Assume

    deg F ≤ r+2,    deg(Y³F) ≤ r+3

in binary coordinates. If F meets every (n−5)-flat, we obtain
weight **≥514 for r≥4**. At r=3 we obtain weight ≥20 on every
eight-flat, useful as an input to scalar projection arguments.
No pin or univariate cost bound on this space is needed.

## An extra isotropic row

On each u=n−4 dimensional flat the support S spans the flat,
since otherwise a disjoint hyperplane would be empty. Put w=|S|.
Use the nondegenerate E-bilinear form

    ⟨v,z⟩ = Σ_{Y∈S} F(Y) v(Y) z(Y)

on E^S. The u+1 binary affine coordinate rows, including one,
are independent over E by span. Together with the row Y³ they
are totally isotropic. Indeed the first degree bound is u−3,
so products of affine forms sum to zero against F. The second
is u−2, allowing an affine test against Y³F. For the self-pairing
use Y⁶=Y²Y⁴ of binary degree at most two. Each vanishing comes
from summing a polynomial of degree <u on the full flat.

An isotropic subspace lies in its orthogonal complement, so
w≥2(u+1). At u≥10 this already gives 22. For u=8,9 suppose
w≤2(u+1)+1. The row Y³ must then be E-affine on S. Thus no four
distinct points of S sum to zero. Indeed on an affine plane
of independent directions x,y the cubes sum to xy(x+y)≠0.

If the values have binary span of dimension ≥2, projection and
averaging over nonzero functionals on that span give a nonempty
binary support of size t≤2w/3≤14. The same affine rows restricted
to it are binary self-orthogonal by projecting the affine product
identities. Thus t is even and their rank is at most t/2. The
points span at most t/2−1 affine dimensions. All unordered pair
differences are distinct, so

    binom(t,2) ≤ 2^(t/2−1)−1,

false at each even t from 2 through 14. Consequently F has one
constant nonzero value on S, and w is even by the constant test.
Only w=2(u+1) remains.

## Excluding equality on eight and nine dimensions

The binary affine rows now generate a self-dual code C of length
w and dimension w/2. A nonzero dual word has even weight because
the ones row belongs to C. Weight two would repeat a point and
weight four would give a plane in S. Thus the minimum distance is
at least six. Let A_i count words of weight i. Then A₀=A_w=1,
A_i=A_{w−i} by complementation, and for j=0,2,4 we have

    Σ_i binom(i,j) A_i = 2^(w/2−j) binom(w,j).

Indeed projection to any j coordinates is onto by the dual distance,
and each pattern occurs equally often. Solving these equations gives

| w | A₆ | A₈ | A₁₀ | A₁₂ | A₁₄ |
|---:|---:|---:|---:|---:|---:|
| 18 | 102 | 153 | 153 | 102 | 0 |
| 20 | 90 | 255 | 332 | 255 | 90 |

On C the sign χ(c)=(−1)^(wt(c)/2) is a character, since every
pair of words overlaps in even weight. Write

    P₁(i)=w−2i,     P₂(i)=((w−2i)²−w)/2.

These are sums of the coordinate signs and of their unordered
pair products respectively. Multiplying either by χ and summing
over C must be nonnegative, as each summand character sums to zero
or |C|. The table gives instead

    Σ_i (−1)^(i/2) A_i P₁(i) = −576     at w=18,
    Σ_i (−1)^(i/2) A_i P₂(i) = −1280    at w=20.

These are unnormalized sums over even indices. This contradiction
proves floors 20 and 22 at u=8 and 9 respectively.

## From 22 to 514

In dimension v with both halves of every hyperplane split costing
at least L, let t be the weight there. With M=2^v each nontrivial
character sum of the support is at most t−2L in magnitude, so

    t(M−t) ≤ (M−1)(t−2L)².

For fixed t>1 the left side divided by M−1 increases with M.
The following exclusions hold at the listed v and all larger ones.
Each row checks the largest excluded t. The difference is concave
and positive also at 2L, covering the intermediate range.

| v | L | t | t(M−t) | (M−1)(t−2L)² |
|---:|---:|---:|---:|---:|
| 10 | 22 | 50 | 48700 | 36828 |
| 11 | 52 | 114 | 220476 | 204700 |
| 12 | 115 | 245 | 943495 | 921375 |
| 13 | 246 | 513 | 3939327 | 3612231 |

The first row needs one more exclusion to reach 52. At t=51 and
v≥11 the same inequality fails already at M=2048. At v=10
let T denote the supported set in affine coordinates. For each
nontrivial character λ put δ_λ=49−(Σ_{x∈T}λ(x))²≥0. Orthogonality
gives Σδ_λ=1023·49−51·973=504. For any nonzero shift z, inversion
of the squared sums gives

    1024 |T ∩ (T+z)| = 51²−49−Σ_{λ≠1} δ_λ λ(z) ≤3056.

The intersection size is even by pairing, hence at most two.
Summing over shifts would give 51·50≤1023·2, impossible.

For r≥4 start at dimension n−4≥9 and apply these four steps.
The result exceeds 512. At r=3 the eight-dimensional floor by
itself does not yield this conclusion.
