# Primary sources and reduction audit

Reviewed during the approved December 12, 2026 JST session. This is an internal
source and statement audit, not external mathematical review or a novelty
certificate. The reviewer read the repository contract and the 058 statements
before reconstructing the reductions below; this was not a blind review.

## What is already classical

[Sloane and Berlekamp, *Weight Enumerator for Second-Order Reed-Muller Codes*,
IEEE Transactions on Information Theory IT-16 (November 1970),
745–751](https://neilsloane.com/doc/Me6.pdf), theorem on printed page 745,
determines the binary second-order weight distribution. At five variables,
the nonconstant weights 8, 12, 16, 20 and 24 have respective multiplicities
620, 13,888, 36,518, 13,888 and 620. Zero and one each occur once.

Here is an elementary conversion to the repository's pin. Translation is
transitive on the 32 input coordinates and preserves each weight class.
Counting incidences between weight-w words and their support coordinates
shows that exactly w A_w/32 words satisfy Q(0)=1. The pinned counts are
therefore 155, 5,208, 18,259, 8,680, 465 and 1 at weights 8, 12, 16, 20, 24 and
32. They independently reproduce the 058 census. The paper does not address
the weighted inverse spectrum or this paired approximation problem.

[Carlet, *Boolean Functions for Cryptography and Coding
Theory*](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf):
Proposition 6, printed page 63, identifies vectorial algebraic degree with
maximum binary weight of canonical univariate exponents. Theorem 8, printed
page 177, characterizes minimum-weight Boolean polynomials by affine-flat
supports. Proposition 55, printed page 194, relates quadratic weights to the
kernel of the polar form; Theorem 10, printed pages 195–196, gives Dickson
normal forms. These are standard inputs. They do not justify arbitrary affine
coordinate changes to the weighted spectrum after division by x.

[Ben-Sasson, Etzion, Gabizon and Raviv, *Subspace Polynomials and Cyclic
Subspace Codes*, arXiv:1404.7739v3](https://arxiv.org/pdf/1404.7739), Definition 2
and Lemma 1, printed page 3, characterize subspace polynomials as monic
linearized polynomials dividing the field polynomial and having simple
roots. Their linear coefficient is nonzero. This supports the classical
vanisher ingredient retained from 058, rather than supplying the weighted
coefficient identity derived there.

These source texts were reopened. Targeted searches also covered quadratic
code subcodes, sparse finite-field polynomials, inverse-function approximation,
and inverse trace nonlinearity. No retrieved source established this weighted
norm-cover optimum or a complete classification of the specific small-support
vectorial quadratics needed here. This limited search does not establish
priority: deductions retain **novelty-unknown** status. Distances of a scalar
trace component from a Reed–Muller code cannot be substituted for simultaneous
correctness of the whole inverse symbol.

## Retraction from the ambient coefficient field

Let E be a subfield of F and let pi:F→E be E-linear with pi(1)=1. For y in E,

    pi(sum_e c_e y^e) = sum_e pi(c_e) y^e.

A coefficient may vanish under pi, but a new exponent cannot appear. The
weighted inverse cost cannot increase, and every old point with G(y)=1
remains correct. The origin stays zero. An independently supplied flag is
unchanged. Together with the inclusion of E-valued seeds among F-valued
seeds, this proves equality of the feasible optima over E and F.

This does not assert that pi commutes with division by an arbitrary x in F.
The projected **seed** is lifted anew. A binary projection is not a substitute
for the E-linear map because it can introduce new canonical exponent positions.
No defect was found in the written 058 reduction.

## Averaging and the charged object

For H=ker N and an inverse word V, define

    Vbar(x)=sum_(h in H) h V(hx).

Scalar input and output multiplication are binary-linear, so degree cannot
increase. Changing the summation variable gives
Vbar(hx)=h^(-1)Vbar(x). Thus x Vbar(x) is constant on every nonzero norm fiber.
The odd order of H preserves each correct inverse value outside a complete
fiber cover and the pin at zero. The unweighted sum of a Boolean flag over H
preserves its degree and pin and makes it norm-invariant.

New actual errors can occur **within** the charged cover. This argument does
not replace a full-cover budget by the number of individually wrong addresses
before averaging. The 058 hypothesis correctly charges the complete cover.

## Same-cap flag audit

The weighted spectrum gives wt(e)≤floor((D+1)/a) for any active exponent of
an inverse of degree at most D. Hence Q=lambda(1+G), with lambda(1)=1, supplies
a flag of lifted degree at most a floor((D+1)/a) without enlarging the inverse
error set. This is at most D unless D is congruent to a−1 modulo a. At a=2,
D=4, inverse-only and joint optimum cover sizes therefore coincide. The
theory branch independently reconstructed the same observation; its proof and
precise quantifiers are recorded in the separate theory note.

## Scope attacks to retain

1. General affine transformations preserve Boolean degree and flag weight,
   but need not preserve the weighted inverse exponent set. A Dickson form
   classifies flag geometry; it is not by itself a valid orbit reduction for
   the paired search. Multiplicative scalar changes are valid because they
   only rescale canonical coefficients.
2. The whole-cover hypothesis is essential for both averaging operations.
3. Coefficients and the flag are fixed before the input. Input-dependent
   polynomial, projection or flag choices would change the problem.
4. Finite classification at GF(32) does not establish an asymptotic statement
   at growing b. It also does not by itself supply a full verifier or an
   escape from the three proof barriers in the repository map.

## Final bounded source review of the exhaustive checkers

The same-model audit agent, with shared prior context, inspected
[search_covers.cpp](search_covers.cpp) and
[verify_exhaustive.cpp](verify_exhaustive.cpp) after the research lead reported
the completed target-15 runs. This pass read source and checked mathematical
coverage; it did not rerun the exhaustive tests or claim an independent proof
kernel. No mathematical-coverage or elimination defect was found.

The target 15 excludes **every permitted inverse seed with at least 15
nonzero successes**, not just pairs with a preselected flag. By the free-flag
reduction, such a seed supplies a pinned quadratic Q supported on at most
32−15=17 total seed points. The classical quadratic weight list forces this
support size to be 8, 12 or 16, so the three enumerated classes suffice.
Multiplicative scaling rescales the eleven field coefficients without changing
the exponent set and bijects successful sets. Either implementation's choice
of one representative per scalar orbit is therefore valid.

The first checker uses finite-field elimination on eleven coefficients.
Its contradiction pruning removes only inconsistent prefixes; when rank
reaches eleven, a unique solution determines exactly which remaining inputs
can extend the chosen success set. Its binomial completion counts are sound.
The second checker expands those coefficients into 55 binary unknowns and
explicitly tests each target subset, using a different field multiplication
algorithm. Its five output equations correctly encode the field target one
as binary coordinate zero equal to one and the other four equal to zero.
The linear systems preserve the common coefficients across all selected
inputs and retain the pin G(0)=0 by excluding a constant term.

The explicit count is

    5 C(24,15) + 168 C(20,15) + 589 C(16,15) = 9,151,616.

These are **flag-indexed** success subsets. A given set of field elements may
appear under more than one flag; the total is not a claim of 9,151,616 distinct
global subsets. Such repetition affects counting interpretation but not
coverage of the infeasibility argument. The source review is internal
corroboration of the finite evidence, not external mathematical review or
formal verification.
