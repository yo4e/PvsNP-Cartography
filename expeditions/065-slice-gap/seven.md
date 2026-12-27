# Quadratic signs close the last two seven-dimensional weights

Under the [same assumptions](four-flat.md), the [slice bounds](six.md)
give at least 26 active points on every six-space in H and at least
58 on every seven-space. We now exclude 58 and 59 on any seven-space.
This uses a quadratic character on the frequency space. No covering
radius result or finite enumeration is needed.

## The quadratic sign test

Let T be the active set on a seven-space in binary coordinates,
w=|T| and f(a)=Σ_{x∈T} (−1)^(a·x). Thus |f(a)|≤w−52 for a≠0.
In the two cases considered we arrange that the vector sum of T is
zero. Then the number k(a) of points with a·x=1 is even. Fix any
ordering of T and define the binary quadratic

    q(a) = Σ_{x<y in T} (a·x)(a·y).

Since q(a)=binom(k(a),2) modulo two and k(a) is even, this is the
parity of k(a)/2. Thus f(a)=w−2k(a) is congruent modulo eight to w
when q(a)=0, and to w−4 when q(a)=1.

Write W(x)=Σₐ (−1)^(q(a)+a·x). For the polar form of q let its
radical be K of dimension 7−r. Squaring the sum, grouping by the
difference d of the frequency pair and summing the character of
the polar form in the other variable yields

    W(x)² = 128 Σ_{d∈K} (−1)^(q(d)+d·x).

The restriction of q to K is linear. Hence W is supported on the
affine r-space defined by d·x=q(d) on K, with absolute value
2^(7−r/2) there. The rank r is even, also forced by integrality
of nonzero W. Consequently

    C = Σₐ f(a)(−1)^q(a) = Σ_{x∈T} W(x)

has magnitude at most 2^(7+r/2)≤512 if r≤4. For r=6 its
supporting hyperplane contains at most w−26 points of T, since
the opposite half has at least 26. Hence |C|≤16(w−26) in that
case.

## Weight 58

If the vector sum were nonzero then 64 nonzero frequencies would
have f(a) divisible by four, hence magnitude ≤4. The remaining
63 nonzero frequencies have magnitude ≤6. This would give
nonconstant energy at most 64·16+63·36=3292, below 58·70=4060.
So the vector sum is zero.

The nonconstant magnitudes are 2 and 6, with 16 and 111 occurrences
respectively by the total 4060. Since 58 is 2 modulo eight, the
quadratic sign makes every magnitude-two term contribute +2 and
every magnitude-six term −6. Thus C=58+16·2−111·6=−576, impossible
since |C|≤512.

## Weight 59

Translate T to make its vector sum zero, using odd weight. Count
the nonzero frequencies by their possible values −1,3,−5,7 with
multiplicities n₁,n₃,n₅,n₇. Let ε be 1 if zero belongs to the
translated set and 0 otherwise. The total count is 127. By energy
59·69=4071 and inversion at zero,

    n₃ + 3n₅ + 6n₇ = 493,
    n₃ −  n₅ + 2n₇ = 17 + 32ε.

Subtracting gives M=n₅+n₇=119−8ε. Also
n₁=2M+3n₇−366≥0. Since 59 is 3 modulo eight,

    C = 59 + n₁ + 3n₃ − 5n₅ − 7n₇
      = 1172 − 12M − 8n₇.

For M=119 one has n₇≥43 and C≤−600. For M=111 one has
n₇≥48 and C≤−544. Both contradict |C|≤528.

## Back to the eight-space

Every hyperplane therefore has weight at least 60. If the total
weight t is at most 128, then 120≤t≤128 and the nonconstant
Walsh energy satisfies

    120·136 ≤ t(256−t) ≤ 255·(t−120)² ≤ 255·64 = 120·136.

Equality on the left would require t=120, whereas equality on
the right would require t=128. This contradiction rules out
the original capped residual on an eight-space. No reduction
to eight-space support is assumed here for the unrestricted
inverse problem.
