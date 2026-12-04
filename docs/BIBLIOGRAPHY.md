# Working Bibliography

This is a working source map, not yet a publication-ready bibliography.

Prefer primary papers and official project pages. Secondary summaries are useful for orientation but should not carry theorem-level claims when the original source is available.

## P vs NP: official problem statement

### Clay Mathematics Institute — P vs NP

https://www.claymath.org/millennium/p-vs-np/

Official Millennium Prize Problem page.

### Stephen Cook — The P versus NP Problem

Official Clay problem description:

https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf

Use this as a canonical source for the statement and historical framing of the problem.

## Core proof barriers

### Baker, Gill, Solovay — Relativizations of the P =? NP Question

Theodore Baker, John Gill, Robert Solovay. **“Relativizations of the P =? NP Question.”** *SIAM Journal on Computing* 4(4), 431–442, December 1975.

DOI: https://doi.org/10.1137/0204037

Primary facts used in `map/BARRIERS.md`:

- for oracle `X`, `P^X` and `NP^X` are polynomial-time deterministic/nondeterministic query-machine classes;
- there is a recursive oracle `A` with `P^A = NP^A`;
- there is a recursive oracle `B` with `P^B != NP^B`.

Research rule: the usual “relativizing methods cannot settle P vs NP” statement is a method-level consequence of these oracle worlds. Keep it distinct from the literal theorem/construction.

### Razborov, Rudich — Natural Proofs

Alexander A. Razborov, Steven Rudich. **“Natural Proofs.”** ECCC TR94-010, 12 December 1994. Conference version: STOC 1994. Journal version: *Journal of Computer and System Sciences* 55(1), 24–35 (1997).

Primary report: https://eccc.weizmann.ac.il/report/1994/010/

STOC DOI: https://doi.org/10.1145/195058.195134

JCSS DOI: https://doi.org/10.1006/jcss.1997.1494

Primary facts used in `map/BARRIERS.md`:

- natural lower-bound properties combine constructivity and largeness and must be useful against the target circuit class;
- the strong limitation on superpolynomial lower bounds for general circuits is conditional on a cryptographic hardness / pseudorandomness assumption;
- the paper separately proves unconditional limitations in narrower settings and analyzes weaker `AC^0`-natural proofs.

Research rule: audit constructivity in the full truth-table length `N = 2^n`, give a quantitative largeness bound, prove usefulness, and state the cryptographic assumption. Do not use “natural” colloquially.

### Aaronson, Wigderson — Algebrization: A New Barrier in Complexity Theory

Scott Aaronson, Avi Wigderson. **“Algebrization: A New Barrier in Complexity Theory.”** ECCC TR08-005 (2008); *ACM Transactions on Computation Theory* 1(1), Article 2 (2009).

Primary report: https://eccc.weizmann.ac.il/report/2008/005/

DOI: https://doi.org/10.1145/1490270.1490272

Primary facts used in `map/BARRIERS.md`:

- Definition 2.1 distinguishes unrestricted oracle access from polynomial-length oracle queries where needed;
- Definition 2.2 defines finite-field polynomial extension oracles agreeing with the Boolean oracle and having uniformly bounded multidegree;
- Definition 2.3 gives asymmetric notions of algebrizing inclusions and separations;
- Theorem 3.7 gives the algebrized interactive-proof containment `PSPACE^{A[poly]} subseteq IP^{A_tilde}`;
- the oracle/extension constructions in Section 5 show that resolving P versus NP requires non-algebrizing techniques in this framework.

Research rule: “uses algebra” and “non-relativizing” are not substitutes for the formal Definition 2.3 audit.

## Probabilistic-degree research for symmetric Boolean functions

Srikanth Srinivasan, Utkarsh Tripathi and S. Venkitesh,
"On the Probabilistic Degrees of Symmetric Boolean Functions,"
SIAM Journal on Discrete Mathematics 35(3), 2070–2092 (2021),
DOI https://doi.org/10.1137/19M1294162 ;
preprint https://arxiv.org/abs/1910.02465 .

The published abstract states an up-to-polylogarithmic-factors classification
of symmetric Boolean functions over fixed-characteristic fields. This does not
validate the exact n=9 GF(2) witness or establish its novelty. Expedition011
keeps an explicit small-n certificate and leaves priority/novelty unknown.

## Polynomial-method context for Expedition 001

### Smolensky — Algebraic methods in the theory of lower bounds for Boolean circuit complexity

Roman Smolensky. **“Algebraic methods in the theory of lower bounds for Boolean circuit complexity.”** Proceedings of the 19th Annual ACM Symposium on Theory of Computing (STOC 1987), 77–82.

DOI: https://doi.org/10.1145/28395.28404

Use for theorem-level Razborov–Smolensky claims, not an AI project's labels. The paper's approximation machinery carries explicit field, circuit, degree, and error conditions; a finite sequence named “approximate polynomial degree” does not by itself instantiate the lower-bound theorem.

## Restricted lower bounds / positive landmarks

### Håstad — switching-lemma / AC0 lower-bound work

Relevant for understanding what successful restricted circuit lower bounds look like.

Before relying on an exact formulation, retrieve the primary paper and record the precise random-restriction distribution, width/depth hypotheses, and quantitative bound.

### Razborov — monotone circuit lower bounds

Relevant restricted-model success.

Before relying on an exact formulation, retrieve the primary paper and separate monotone-circuit assumptions from unrestricted circuit claims.

### Smolensky — algebraic lower bounds for bounded-depth circuits

See the primary STOC 1987 entry above. Relevant for `AC^0[p]` / polynomial-method discussions.

### Ryan Williams — NEXP vs ACC0

A major modern lower-bound landmark connecting algorithms and circuit lower bounds.

Before relying on any exact formulation, fetch and cite the primary paper.

## Formal mathematics and AI

### AlphaProof

Nature:

https://www.nature.com/articles/s41586-025-09833-y

DeepMind overview:

https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/

### LeanDojo

https://arxiv.org/abs/2306.15626

### Gemini Deep Think / Aletheia

https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/

## AI-generated mathematical research

### OpenAI — Sharing AI progress in mathematics

https://openai.com/index/sharing-ai-progress-in-mathematics/

Important methodological details:

- broad portfolio of open research problems
- public manuscripts
- Lean formalization for many results
- reasoning summaries for selected results
- compute disclosure
- revision/citation protocol

### OpenAI — Unit-distance conjecture result

https://openai.com/index/model-disproves-discrete-geometry-conjecture/

Important methodological lesson:

Counterexample discovery can decisively resolve a conjectural direction without producing a giant proof.

### OpenAI — Navier–Stokes research announcement

OpenAI research listing:

https://openai.com/research/index/publication/

Treat any Millennium-level result as requiring independent expert verification beyond model-generated or formal artifacts.

### OpenAI — Advisory Group on Mathematics and AI

https://openai.com/index/advisory-group-on-mathematics-and-ai/

Relevant to publication ethics, disclosure, verification burden, and responsible release of machine-generated mathematics.

## Exact field degree and the projection PCP source

### Claude Carlet — Boolean Functions for Cryptography and Coding Theory

[Author-hosted monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf).
Section 2.2, Proposition 6, printed p. 63, identifies vectorial Boolean degree
with the maximum binary exponent weight in the canonical univariate
representation of degree below the field size. The adjoining discussion
characterizes affine/linearized maps. Reopened and read for Expedition 049.

For Expedition 051, reopened Section 4.1.1, Theorem 7, printed p. 176,
for the standard minimum nonzero support `2^(n-r)` of Boolean degree-r
polynomials. The expedition gives its own elementary proof and separately
derives the translation-stable-code and source-incidence consequences;
these consequences are not attributed to this theorem as novelty claims.

For Expedition 052, reopened Theorem 7 and its following maximal-monomial
remark. The odd-parity-on-fibers argument is a standard ingredient in the
explicit source family's exact approximation-distance proof, not a new
Reed--Muller distance result.

### Eli Ben-Sasson and Emanuele Viola — Short PCPs with projection queries

[ECCC TR14-017, February 9, 2014](https://eccc.weizmann.ac.il/report/2014/017/download/).
For Expedition 049, the relevant passages are Lemma 1.6, pp. 4–5;
Definition 5.1/Lemma 5.2, pp. 13–14; equations (2)–(5), pp. 14–15; and
Claims 5.4–5.5, pp. 15–16. These specify the gate encoding and source outer
residual, not the repository's newly written degree-transfer deductions.
The unnormalized selector has a nonzero selected value, not necessarily one;
see the [targeted audit](../expeditions/049-accepting-seed-degree/source-audit.md).

For Expedition 050, reopened Section 6, Definition 6.2 and equations
(6)–(9), printed pp. 16–21, for the actual affine bases, recursive
interpolation and shared query semantics. Theorem 2.2, pp. 6–7, and the
Theorem 1.5 proof, pp. 8–9, supply the direct structured-CSP comparison.
These passages do not state the new common-envelope or all-gate degree
bounds; those are scoped repository deductions, with novelty unknown.

For Expedition 051, Theorem 2.2 and Section 5.2 were reopened to retain
the complete source domain, fixed-beta XOR reads, and source residual
range term. Theorem 1.5's proof provides the existing exact-source
comparison. Approximate-source failure bounds and the `3d-2` Boolean
translate calculation are separately written deductions.

For Expedition 052, reopened Theorem 2.2 and its direct exact-source
application in the proof of Theorem 1.5. The explicit new family satisfies
the fixed-XOR template syntax; membership in the image of one specified
machine reduction is not established. The necessary degree factor for the
repository's robust lift is a separate, novelty-unknown deduction.

### Emanuele Viola — New lower bounds for probabilistic degree and AC0 with parity gates

[ECCC TR20-015, revision 5, January 12, 2021](https://eccc.weizmann.ac.il/report/2020/015/revision/5/download/).
Theorem 12, printed pp. 12--13, reconstructs Williams' algorithm for the
number of ones of a degree-d GF(2) polynomial in time
`2^(n-Omega(n/d)+O(log n))`. Reopened for Expedition 051's direct-source
comparison. Coefficient-list construction, type enumeration and the
unary hierarchy clock remain separately charged; this source does not
establish the proposed robust compiler converse.

Theorem 12 was reopened again for Expedition 052's degree/counting ledger.
Its counting bound is imported; coefficient-list construction, polynomial
clause counts and the missing approximate full-proof construction remain
separate costs.

### Ludovic Patey — The complexity of satisfaction problems in reverse mathematics

[Author-hosted extended paper](https://ludovicpatey.com/media/research/dichotomy-extended.pdf),
February 6, 2015. Theorem 3.9, printed p. 9, restates and attributes
Horn/dual-Horn/affine/majority closure characterizations to Schaefer.
This is a later restatement, not the original characterization's proof.
Expedition 052 gives its own elementary Horn/dual-Horn closure argument
and separately derives the finite translation-orbit quotient. The original
Schaefer scan was located but could not be opened during this session.

### Eli Ben-Sasson and Madhu Sudan — Short PCPs with Polylog Query Complexity

[Author-hosted full paper](https://people.csail.mit.edu/madhu/papers/2005/rspcpp-full.pdf),
SIAM Journal on Computing 38 (2008). Lemma 6.13, printed p. 591, gives
the bivariate agreement bound for arbitrary product sets with degree
conditions d1<=|A|/4 and d2<=|B|/8, using a universal field-independent
constant. Reopened for Expedition 050 to check that the source038
distance argument survives an O_a(k)-bit ambient extension. The new
Boolean circuit's actual clause count must still be charged separately.
See [source audit](../expeditions/050-uniform-recursive-degree/source-audit.md).

## Reed–Muller information sets and joint approximation

Expedition 053 uses the binary information set in Key, McDonough and Mavron, Theorem 1 and Corollary 2, together with Hoeffding's Theorem 2. Elimelech, Wei and Schwartz, Proposition 13, gives the applicable generalized covering radius at order k−2. Carlet, Feukoua and Sălăgean, Corollary 37, covers the inverse function's hyperplane degree stability. The source audit links the primary texts and distinguishes the existing coding results from the shared verifier and prescribed-witness deductions. [Statements and sources](../expeditions/053-root-distance/source-audit.md)

## Meta-rule

No citation should be included merely because an AI remembered it.

For theorem-level work:

1. retrieve the source
2. read the relevant statement
3. record the exact assumptions
4. distinguish the paper's theorem from our paraphrase
5. cite stable source information
