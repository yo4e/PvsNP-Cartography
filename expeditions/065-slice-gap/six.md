# At least 26 active points in each six-space

Under the [four-flat hypotheses](four-flat.md) write S for the
support of R inside the eight-space H. For every affine subspace
of H of the indicated dimension, the following are lower bounds
on its intersection size with S.

| Dimension | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|
| Lower bound | 1 | 10 | 26 | 58 | 125 |

The initial condition |S|≤128 remains in force. In particular the
possible total weights are confined to 125 through 128. The [quadratic sign test](seven.md)
then excludes this entire interval.

## Five-space rank

On a five-space the support spans the entire space: otherwise a
complementary four-flat would have no support. Let w be its weight.
The w vectors (R(Y),Y R(Y)) at supported positions are distinct
and nonzero. They therefore have binary rank at least
⌈log₂(w+1)⌉. Their binary component rows are orthogonal to the
six independent affine checks restricted to the support, since a
product of degrees ≤3 and ≤1 has degree below five and sums to zero.
Thus 6+⌈log₂(w+1)⌉≤w. For w≤5 even spanning is impossible.
At 6≤w≤7 the left side is 9, and at 8≤w≤9 it is 10.
Consequently w≥10.

## Walsh counts on a slice

Identify an affine h-space with its binary coordinates, set
Q=2^h, and let T be the coordinate support with w points. Write

    χₐ(u) = (−1)^(a·u),    f(a) = Σ_{u∈T} χₐ(u).

If each hyperplane has weight at least L, then w≥2L and for every
nonzero a the two half counts give |f(a)|≤w−2L. By orthogonality,

    w(Q−w) = Σ_{a≠0} f(a)² ≤ (Q−1)(w−2L)².
    Q · 1_T(u) = Σₐ f(a) χₐ(u),
    Q · |T ∩ (T+u)| = Σₐ f(a)² χₐ(u).

The last identity follows by expanding the square and summing
first over a. For u≠0 the intersection size is even, by pairing
x with x+u. Also f(a) modulo 4 is w minus twice the binary dot
product of a with the vector sum of T.

## Six-space endpoint attack

Here Q=64, L=10. For 20≤w≤23 the energy on the left is at least
20·44=880 and the upper bound at most 63·9=567. Next suppose
w=24. The nonconstant sums have magnitudes 0,2,4, and their total
squared deficit from 4 is 63·16−24·40=48. The number of magnitude
two sums is either zero or 32 by the mod-four rule. It must be
zero since 32·12>48. Thus exactly three nonzero frequencies have
zero sum and every other nonzero frequency has magnitude four.
Write N(u) for the sum of the three exceptional characters at u.
For u≠0 the correlation identity gives

    64 · |T ∩ (T+u)| = 24²−16−16N(u) = 560−16N(u).

The right side is divisible by 128, forcing N(u)≡3 mod 8.
Among −3,−1,1,3 only 3 qualifies. This would make each exceptional
character identically one, impossible at nonzero frequency.

For w=25 translate T so its vector sum is zero. Such a translation
exists because the size is odd. Nonconstant sums now lie in
{1,−3,5}. Let n₁,n₃,n₅ count the three magnitudes. Their total
is 63 and n₁+9n₃+25n₅=25·39, giving

    n₃ = 114−3n₅,    n₁ = 2n₅−51.

Inversion at zero gives 16n₅−368=64·1_T(0). Hence n₅=23 or 27.
The former makes n₁ negative, so n₅=27 and n₁=3. Let N(u) be
the sum of the three magnitude-one characters and P(u) the sum
of the magnitude-five characters. For u≠0,

    64 · 1_T(u) = 28 + 8P(u) + 4N(u),
    64 · |T ∩ (T+u)| = 616 + 16P(u) − 8N(u)
                      = 560 + 128 · 1_T(u) − 16N(u).

The same divisibility argument is impossible. Thus w≥26.

## Propagation

Use L=26 at h=7. For 52≤w≤57 the energy is at least
52·76=3952 and the bound at most 127·25=3175, so w≥58.
At h=8 with L=58, the range 116≤w≤123 has energy at least
116·140=16240 against at most 255·49=12495. At w=124 the
energy 124·132=16368 still exceeds 255·64=16320. This gives
the last two bounds in the table.
