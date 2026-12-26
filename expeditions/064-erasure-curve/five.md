# Prescribing all five outside erasures

Use the [nine-block interpolation lemma](../063-flat-flag/discovery.md)
in characteristic two. The ambient extension degree is fixed at **2**.
Here lower-case **a** denotes a field parameter. Write σ for the singleton
block and reserve s=b−5 for the precision.

## Data sufficient for the construction

Seek x,a in E=GF(2^b). Define

    w=x²,    r=(a+1)w,    l=aw,    u=1+r,    z=1+l,
    c=x+w²(a²+a+1)+a,     d=w(w²+1)(a²+a)+x(x+1),
    L(Y)=Y³+cY+d,         T(Y)=Y L(Y),
    σ=T(1),    i=T(x),    k=T(x+1)=σ+i,
    p=T(u),    q=T(z),    h=T(w)=p+q.

Require all three conditions below.

1. d≠0 and L has three distinct roots in E.
2. p,k,σ,h are binary linearly independent.
3. The following polynomial vanishes.

       e(x,a)=h³+σ h²+(pσ+σ²+k²+σk)h+σ(p²+σ²).

Then W=ker T consists of zero and the three roots of L. Since T is
binary linear, W is a two-space. Put U=span(p,q), K=span(p,k,σ,h)
and H=T⁻¹(K). These have binary dimensions 2, 4 and 6 respectively,
since all four generators of K have lifts. The flag marks T⁻¹(U).
Take the nine distinct block labels

    S = U ∪ {σ, i, i+p, k, k+q}.

Independence separates the three outside cosets. For P(X) the monic
polynomial with root set S, write e_j for its j-th elementary symmetric
coefficient. The factor on U is X⁴+(p²+pq+q²)X²+pqhX. The outside
factor is

    (X+σ)(X²+pX+i(i+p))(X²+qX+k(k+q)).

Its first and third elementary coefficients are σ+h and
h(k²+σ²+σk)+σ³. Multiplication gives exactly e₃=e(x,a).

## Why the interpolation numerators stay nonzero

On S put A(y)=(y²+e₁ y+e₂)/P′(y), extending by zero on K.
The expansion at infinity in 063 gives m₆=1 and
m₀=m₁=m₂=m₃=m₄=m₅=m₇=m₈=m₉=0, where m_j=Σ A(y)y^j.
This calculation remains valid before we know any numerator is
nonzero. In particular, A annihilates both f(y) and y f(y) for
every binary coordinate f on K, since y,y²,y⁴,y⁸ span the linear
forms over E.

Take basis p,q,σ,k. The σ coordinate selects σ,i,i+p on S. Adding
the k coordinate to it selects σ,k,k+q. The two checks on each
triple determine its pair from A(σ). For example,

    A(i)+A(i+p)=A(σ),    i A(i)+(i+p)A(i+p)=σ A(σ).

This gives the following table of multipliers of A(σ).

| y | i | i+p | k | k+q |
|---|---|---|---|---|
| A(y) / A(σ) | 1+k/p | k/p | 1+i/q | i/q |

The p coordinate selects p,h,i+p. Its two checks give
q A(h)=i A(i+p). The q coordinate and the constant check complete
the plane.

| y | h | p | q | 0 |
|---|---|---|---|---|
| pq A(y) / A(σ) | ik | k(q+i) | i(p+k) | (p+k)(q+i) |

These are identities after clearing A(σ). If it were zero, the
whole table would vanish, contrary to m₆=1. Independence makes every
multiplier nonzero. In particular e₂≠0 follows at y=0.

## Solving the pair constraints first

On the five outside blocks take B(y)=A(y)/Y at the following lifts.

| y | σ | i | i+p | k | k+q |
|---|---|---|---|---|---|
| Y | 1 | x | x+u | x+1 | x+1+z |

Each chosen lift is nonzero because its block label is nonzero.
By the first table, B(i)+B(i+p)=B(σ) is equivalent to

    1=(1+k/p)/x+(k/p)/(x+u)
    ⇔ (x+1)(x+u)=(k/p)u
    ⇔ L(x+1)=(x+u)L(u).

The difference in the last equality factors as

    (x+1+u) [L(r)+x(r+1+x)].

The other pair exchanges x with x+1 and u with z. Its corresponding
bracket is L(l)+(x+1)(l+x). Thus we can prescribe both pairs by
solving two linear equations in c,d. Since r+l=w, substitution gives
exactly the c,d above, with

    L(r)=x(r+1+x),    L(l)=(x+1)(l+x).

These identities also hold as polynomial identities before imposing
e=0. They follow using r²+rl+l²=w²(a²+a+1) and rl=w²(a²+a).
Consequently B(σ)=B(i)+B(i+p)=B(k)+B(k+q).

Set B(h)=A(h)/w, then set B(p)=B(h)+B(i+p), B(q)=B(h)+B(k+q)
and B(0)=B(σ)+B(p)+B(q)+B(h). Give B value zero elsewhere on K.
This kills its four coordinate sums and the constant sum, giving
degree at most two by the dimension calculation in 063. The residual

    R(Y)=(A(T(Y))+Y B(T(Y)))/A(0)    for Y∈H,    zero elsewhere

now meets the weighted cap by 063. It has R(0)=1. On each outside
block exactly one position is erased since both coefficients are
nonzero. The flag charges its own four blocks in full. The joint
count, including the pin, is therefore **16+5·3=31**. The extra
erasure at w on the h block gives inverse count at most 30.
This count concerns the constructed pair and leaves unrestricted
error optimality open.

## Degrees for the existence step

The [specialization argument](sextic.md) uses bidegrees in (x,a).
The bounds for c,d are (4,2),(6,2) respectively. The identities
above yield

    p=σ+xr(r+1+x),    q=σ+(x+1)l(l+x).

Thus p,q,σ,h,k all have bidegree at most (7,2), including k by direct
substitution in T. It follows that e has bidegree at most (21,6).
