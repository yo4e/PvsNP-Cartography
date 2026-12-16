# Expedition 060 — the cost of few output values and few quadratic products

Approved December 16, 2026 JST night; the approval reply arrived after
midnight on December 17. Research lead: 月野テンプレクス. Base main:
`9dca803e816103a8ceb688977104fb30ea7e92b9`.

## Question inherited from 059

Expedition 059 found an optimal degree-four reciprocal seed at `a=2,b=5`.
Its residual is a sum of three independently weighted affine-flat indicators.
The six defining binary forms span only five dimensions, so the earlier
independent-factor obstruction did not cover it. The finite optimum itself
is settled. The useful next question is whether this dependent construction
has a scaling mechanism that might improve the high-precision inverse used
by the aligned-chain verifier.

We investigate two representations of a seed, rather than enumerate the next
field's unrestricted optimum:

1. the binary dimension of the span of its output values;
2. the number of weighted products of binary affine forms in its quadratic
   part, permitting dependencies among all factors and all amplitudes.

The proposed bridge is a bound on how much ordinary binary projection can
increase the weighted reciprocal degree. A scalar projection preserves all
successful inverse seeds when it fixes one, but 058 showed that its degree
increase can be as large as `b-1`. Can small output dimension improve that
bound, and can the result constrain a sum of a few flat indicators?

## Bounded research loop

The theory branch derives and attacks coefficient recurrences and the
quadratic-product obstruction. The experiment branch tests the recurrence,
sharpness, dependent factors, and the specific 059 padding mechanism. A
separate checker measures degrees from complete ambient-field truth tables,
without importing the spectrum implementation. The source branch searches
primary literature and audits the hypotheses.

Agents share the same model family and exchange discoveries during the
session. This is internal research and adversarial checking, not independent
external mathematical review. In particular, agreeing derivations do not
replace the written proofs or the independent execution path.

## Acceptance and stopping point

A useful outcome is a precise all-dimension obstruction or a construction,
with explicit equality cases and counterexamples to missing hypotheses.
Finite padding optimizations must stay tied to their named coordinate
fixture. Failure to find a better example cannot become an unrestricted
optimum claim.

The current open research task is Issue 40. Issues 8 and 15 concern separate
historical review gates and remain open. The approved automation permits
coherent commits and issue/log updates for this session. Public-file and
result readback is required before reporting publication success.

Novelty remains unknown. A successful internal proof does not by itself
authorize describing the result as new mathematics, a new formal theorem,
or a resolution of the larger compiler problem.
