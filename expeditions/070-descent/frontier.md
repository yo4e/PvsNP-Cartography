# What carries to a smaller error budget?

Separate follow-on, conditional on the same [setup](orientation.md).
Take a≥3, even s≥4 and b=2a+3+s. The [066 comparison](../066-maximal-flats/frontier.md)
leaves the reciprocal degree at L=a(s+2) or L+1. The flag in this
setting can always accompany a putative degree-L solution, by
absolute trace on the odd-degree field. The argument below gives a candidate decision for **a≥8**.
The small values of a remain a separate question.

For a minimum-span witness at L write h=2a+3+r as before and d
for the maximum dimension of a zero flat in H. These are necessary
conditions from this session.

| r | what would have to survive |
|---:|---|
| 1 | d≤4 and value rank ≤4. Impossible for a≥8. |
| 2 | d≤5 and value rank ≤4. Impossible for a≥6. |
| 3 | d=6 and value rank ≤4. Impossible for a≥8. |
| ≥4 | excluded by the small support count below and the large-flat argument. |

## Upper bounds on the empty dimension

For r=1, a≥4 use [the smallest-span exclusion](hyperplane.md).
For a=3 the same argument at d=5 uses N=32, for which the final
integer bound on g is 22>2N/3. For d=6,7,8 apply [067's two
coefficient tests](../067-two-factors/ten.md) on the same ten-space.
Here is why changing the ambient field is allowed. The extension
by zero adds s−1 to the degree, so terms YB,Y²C remain capped.
The counts of independent good labels still use only 512 points.
The threshold for vanishing moments is still

    3 wt₂(q)−v₂(q+1) < 3b−3(s+2)−1 = 20.

Thus the ten-bit masks of weight eight with at least five trailing
ones and the mask 511 still pass. The Moore basis and the
degree-1024 subspace polynomial use the ten directions of H.
Consequently both tests and the final pin contradiction of 067
carry over. For r≥2, [the two-slice argument](full.md) applies
for every a≥3.

## Five independent functions suffice

For r=1,2,3 a value rank ≥5 gives five independent binary
component functions. For each of their 31 nonzero combinations
protect its own highest form in the [restriction argument](descent.md).
Its degree can vary between zero and r+2. A constant one needs
no protection. There are at most 31(2^(r+2)−1) forbidden normals
at each cut, fewer than 2^(r+10)−1 available even at the last cut.
All combinations remain nonzero, so the resulting (r+9)-flat
still has value rank ≥5. It has weight ≤512 by averaging at each
step. At a=3 no cuts are required.

For r=1,2, [the small spaces](transfer.md) force d≥r+4.
For r=3 the [twelve-space argument](twelve.md) forces d≥7.
Both conclusions violate the large-flat exclusions. Value rank
≤4 is therefore necessary, and top rank is at most value rank. The quartic rank
bound of 069 is **not** automatically available on a proper subspace.

Here is a coarse way to rule out small rank when h is large.
On H put t=r+2 and take a basis b₁,…,b_ρ of the top image.
Write the degree-t form as Σ bⱼPⱼ for binary forms Pⱼ.
The Xᵢ(u)=u^(2^i), 0≤i<h form a basis over E by the ordinary
root bound. By T(t), taking Frobenius powers of coefficients in
binary coordinates gives

    Xᵢ ∧ Xᵢ₊₁ ∧ (Σ bⱼ^(2^i) Pⱼ) = 0,     0≤i<h−1.

Consider any t-set of basis indices. At most 2t of these h−1
edges touch it, in at most t runs. The untouched positions
therefore contain four consecutive edges if h−1−2t>3(t+1).
The coefficients of the Pⱼ on this set are then killed by four
successive rows of the Moore matrix. At ρ≤4 the first ρ rows of
this run have full rank. A row dependence would give a nonzero
linearized polynomial of degree ≤2^(ρ−1) on 2^ρ roots after the
common Frobenius shift. All coefficients vanish, impossible.
This gives initial cutoffs a≥8,10,12 for r=1,2,3 respectively.
For r=2,3 the [terminal-coordinate test](terminal.md) sharpens
these to a≥6,8 by using weight and contracting to a cubic.
Here T(4) has density ≤1/4 on 2a+5 directions, while T(5)
has density ≤1/8 on 2a+6. This gives the table.

## The larger spans

To bound d from below, restrict to a light (r+9)-flat by
averaging over a parallel partition. It contains at most 512
supported points and retains T(r+2). For r≥4, [the short support
count](short-support.md) forces an empty (r+4)-flat there.

At r=3 suppose no six-flat were empty. Every seven-flat would
have full support span. With degree ≤5, the eight independent
affine test rows on supported positions are orthogonal to each
binary output component, so weight is ≥9. Propagate the character
bound of [the slice calculation](full.md) from dimensions seven
through twelve. The successive floors are

    9, 23, 53, 117, 249, 520.

This contradicts 512 and leaves d=6.

## Consequence conditional on these arguments

At a≥8 every row is excluded, independently of the even integer
s≥4. With the [066 upper construction](../066-maximal-flats/construction.md)
this would give L+1 for both minima. This deduction involves the
formal parameters of the lift, not an enumeration over a or s.
It does not change the precision exponent to an arbitrary function
of b outside the specified relation b=2a+3+s.

## Next concrete case

Take a=3, s=4, b=13. The degree is 18 or 19. A candidate at
18 must survive in dimension 10, 11 or 12 with at most four
independent output bits. In the twelve-space,
a maximal empty six-flat leaves 63 nonempty parallel slices
of type T(4) with parameter k=2 and a total budget of 512.
Each has weight at least six, so at least 19 have weight ≤8
(otherwise 18·6+45·9>512). Both top moments vary linearly with
the six label bits. At k=2 the second moment tensor has order
one, so the two-normal contraction in [full.md](full.md) is
unavailable. Test the simultaneous realization of the light
labels, using their actual field coordinates in the cube sums.
In the two smaller spans one needs an affine-space version of
the output rank exclusion, or another way to force a large
empty flat. These are separate tasks.
