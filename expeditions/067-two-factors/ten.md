# The hyperplane case

Assume the support spans a ten-dimensional H. By factoring the
outside bit, [T(3)](orientation.md) holds there. The cubic part T
is nonzero. Otherwise on E the degree is ≤3, so the allowed
exponents satisfy 4 wt₂(e)+v₂(e)≤16. This contradicts
[066 at a′=4, m=9, s=2](../066-maximal-flats/conclusion.md).
The change of a is only a comparison of seed conditions.

## A four-flat must vanish

Write T in binary coordinates as a vector-valued alternating
three-form, and r for the binary dimension of its value span.
Put Xᵢ=Y^(2^i) on H, with X₀,…,X₉ an E-basis of linear forms by
root counting. In fact r≥3. Otherwise write T=cP+dQ with binary
forms P,Q, using independent c,d (allow Q=0). Taking powers on
coefficients in the binary basis gives

    Xᵢ ∧ Xᵢ₊₁ ∧ (c^(2^i)P+d^(2^i)Q)=0   for 0≤i≤8.

Each triple of indices misses at least three of these nine edges.
Two such equations force both coefficients on the triple to vanish
in the X basis, since c/d has 11 distinct conjugates. This is
impossible.

Let tᵢ be the average number of wholly zero cosets in H per
i-dimensional direction. Then t₀≥512 and

    tᵢ₊₁ ≥ tᵢ(tᵢ−1) / (2(2^(10−i)−1)).

For a fixed direction, pairs of zero cosets correspond exactly to
zero cosets of its one-dimensional extensions. Count these incidences
and use convexity. We get t₃>0.463. For three independent uniform
draws (repetitions allowed), any nonzero scalar alternating
three-form evaluates to one with probability at least
(7/8)(3/4)(1/2): its radical has codimension at least three and a
nonzero first contraction has rank at least two. Average over binary
projections of T. A nonzero value gives one half the time, so
Pr[T≠0]≥2(1−2^(−r))·21/64≥147/256. Conditioning on linearly
independent draws cannot lower this. Hence at most 109/256 of
three-directions can have even one zero coset. Since 109/256<t₃,
some have two, giving an empty four-flat.

## A decomposition respecting the cap

Write R=A+YB+Y²C on H with A,B,C quadratic or lower. Extending
YB,Y²C by zero to E preserves the cap by the tracked-bit argument
in [the cut proof](eleven.md). Thus the extension of A is capped,
with A(0)=1, for **every** such decomposition.

Let D be an empty flat of maximum dimension d≥4, with direction U
and j=10−d≥2 label bits, empty label zero. As before every other
label is nonempty and the support spans the preimage of every
label plane through zero. We may arrange that A,B,C all vanish
on D. On D the quadratic parts of B,C satisfy
X₀∧B₂+X₁∧C₂=0. In a basis starting with X₀,X₁ this gives
B₂=X₀∧L+X₁∧M, C₂=X₀∧M+X₁∧N. Extend these linear forms and
add YL+Y²M and YM+Y²N respectively, compensating in A by
Y²L+Y⁴N. Now cancel the remaining affine restrictions of B,C
by extending them and compensating A again. Consequently the
triple is affine on each slice with linear parts linear in its
label.

Call a nonzero label good if its support is contained in a
hyperplane of the slice. The factored word is σ(Y)=c+eY+fY²
there, with at most two holes. Write K=2^(d−1).
The [quadratic bounds](quadratic.md) apply to every other label.

## Large flat, d=6,7,8

The table bounds how few good labels there could be by charging
K−2 on each and the indicated minimum elsewhere.

| d | j | Nongood minimum | Good labels required at least | Independent labels needed |
|---:|---:|---:|---:|---:|
| 6 | 4 | 39 | 9 | 3 |
| 7 | 3 | 88 | 4 | 2 |
| 8 | 2 | 174 | 1 | 1 |

Choose j−1 independent good labels as unit vectors and extend
to a basis with affine coordinate functions qᵢ. On a zero half of
each chosen slice A+YB+Y²C=0. The symmetric-matrix calculation in
[the quadratic proof](quadratic.md) gives B=b+αY+βY² and
C=c+βY+γY² on that half. Add these formulas multiplied by qᵢ
to B,C respectively, changing A accordingly. This changes A by
qᵢ(bY+(c+α)Y²+γY⁴), still quadratic. The three entries now vanish
on those halves and on D.

Two tests on the extended A will suffice. In the X₀,…,X₉ basis
there are no quadratic pairs with both indices ≥5. Test with the
ten-bit mask missing exactly the two indices. Its weight eight
and at least five trailing ones force a zero moment as in
[the cut proof](eleven.md). Only the matching pair can contribute
and its multiplier is the nonzero Moore determinant. Also the
linear coefficient at X₉ is zero. Indeed for the monic subspace
polynomial P of H, its derivative ρ is constant nonzero (multiply
successively over two cosets to get linearization). Interpolating
A on H by Σ_{z∈H} A(z)P(Y)/(ρ(Y+z)), only the leading term of P
contributes at powers ≥512. The coefficient at 512 is thus
Σ A(z)z^511/ρ, forbidden since 27−9<20.

Retain indices 5,…,9 by projection π. The linear parts πqᵢ are
independent over E, since any combination with only low terms
would vanish on U and have degree ≤16, forcing zero. Express A as
Σ qᵢ Lᵢ with affine Lᵢ since it vanishes on D. Then
Σ πqᵢ∧πLᵢ=0. Extending the projected q's to a basis shows that
the πLᵢ lie in their span with symmetric coefficient matrix.
Subtract these combinations of q's. Off-diagonal terms cancel and
diagonal squares reduce to the same q's. We obtain

    A = Σ qᵢ (pᵢ + Σ_{t=0}^4 bᵢₜ Xₜ).

For each selected label the parenthesis has ≥32 roots, so vanishes
identically. The X₉ test now kills the last pᵢ: multiplying a low
term by a repeated factor contributes at most X₅, and a nonzero
binary linear form has a nonzero X₉ coefficient by its 512 roots.
This contradicts A(0)=1.

## Five-flat, d=5

There are 31 nonempty labels. For a good label with an empty half
make the preceding symmetric change locally. Its linear part as a
triple becomes σℓ, a nonzero coefficient triple σ times a nonzero
binary form ℓ. Here σ is also the amplitude on the other half.
The change of the linear part belongs to the space of maps

    J(u)=(b u+(c+α)u²+γu⁴, αu+βu², βu+γu²).

Each nonzero map has binary rank ≥4: a nonzero last or middle
entry has at most two roots, and the first alone has the same
property. The representative σℓ is therefore unique. On a line
of good labels the three representatives sum to a J of rank ≤3,
hence sum to zero. Three nonzero simple tensors summing to zero
have a common factor (otherwise the first two sum to rank two).
A common ℓ would put all three supports in translates of a single
four-space, contradicting span. Thus the σ agree.

Join two good labels if their sum is good. Let g be the number
of good labels, p=31−g, c the number of distinct triples σ and
q the number of nongood labels representable as sums of two good
ones. Relative to 16, nongood labels cost at least two extra.
For each of the q sums choose a representation. After a local
change by a J its triple has linear part the sum of the two
representatives, of rank at most two. If the image omits zero
there are at most eight zeros from four nonzero triples. If it
contains zero, rank zero or one would give an empty or good slice.
At rank two there are eight positions with zero triple and at
most two more roots from the sum triple. Charge roots of the
individual endpoint triples separately. Across all these sums
and the good labels each distinct σ can supply at most two
positions, since slices are disjoint. Thus

    2p+4q ≤ 16+2c ≤ 16+2g,    g≥12+q.

For g≤15 the graph has minimum degree ≥g−1−q≥11>g/2, hence
c=1, contradicting p≥16. At g≥16 every nongood nonzero label is
a sum: disjointness from a translate would require complementary
sets and hence membership of that label. Thus q=p, giving g≥22.
Minimum degree ≥2g−32>g/2 again gives c=1. Every nongood label
then has a representative of rank at most one and image omitting
zero, so costs at least twelve extra. Thus 12p≤18, p≤1.

Take the common σ and put the representative zero at label zero.
At the possible remaining label take the sum of two representatives.
All representatives now have image in the line of σ and agree with
the original linear parts modulo J. Their sum on every line is
therefore zero by rank. The required J corrections depend linearly
on labels and can be performed globally by the qᵢ changes above.
The corrected triple modulo the line is constant on each slice,
quadratic in its label and zero except possibly once, hence zero
by minimum weight. Here on good labels its affine offset also
agrees modulo the line: two local corrections giving the same J
differ by zero as functions, since the five parameters of J are
unique.

The pin makes A Boolean and R=(1+eY+fY²)A for some e,f. The
weight of A is at most 514 and divisible by four: in the integer
expansion of an XOR of quadratic monomials, single and double
products have multiples of four as weights and higher products
have coefficients divisible by four. Hence it is ≤512. Its
extension has degree ≤3 and is capped, contradicting the same
a′=4 comparison as at the start. Only **d=4** survives this proof.
