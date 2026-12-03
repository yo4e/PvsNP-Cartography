# Primary-source comparison and claim boundaries

December 3, 2026 JST. This is a targeted comparison, not a completed
priority search. All new scoped deductions retain novelty-unknown.

## Sources actually inspected

1. Ben-Sasson and Viola, *Short PCPs with projection queries*,
   [ECCC TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/),
   February 9, 2014, Theorem 2.2, printed pp. 6--7, and its exact-source
   application in the proof of Theorem 1.5, pp. 8--9. Reopened this session.
   The theorem supplies fixed-beta XOR reads and polynomially many types
   for a machine reduction. It does not identify every syntactically
   valid offset table as an output of that fixed reduction. Our family
   verifies the interface directly; that image question stays open.
2. Claude Carlet, *Boolean Functions for Cryptography and Coding Theory*,
   [author-hosted monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf),
   Section 4.1.1, Theorem 7 and its following remark, printed p. 176.
   Reopened this session. Its proof uses the odd parity of a restriction
   with a top ANF monomial and counts disjoint fibers. The source-distance
   lower bound here is an elementary application of that known principle,
   not a new Reed--Muller distance theorem.
3. The closure background in [source-structure.md](source-structure.md)
   explicitly distinguishes Patey's later restatement from Schaefer's
   original characterization. The original scan was located but could
   not be opened. The Horn and dual-Horn closure arguments used here are
   proved directly; no unread original proof is claimed as inspected.

## What is imported, and what is derived here

| Ingredient | Evidence and scope |
| --- | --- |
| Structured source syntax and exact direct-counting comparison | BV14 primary source. |
| Top-coefficient parity / support counting | Standard Boolean algebra; Carlet primary monograph and an explicit proof in obstruction.md. |
| Full-codeword rounding and actual clause-failure charge | Written 050 full-degree bridge, with its stated imported RS agreement lemma. |
| RS degree rigidity for arbitrary shared tuples | Written 051 degree-rigidity proof, reread; no new proof-kernel run. |
| Three-product family, exact Delta_d and necessary leading degree factor | This expedition's explicit construction and conditional-on-compiler deduction; novelty unknown. |
| Horn orbit quotient and affine derivative-chain limit | Written arguments here with bounded computational controls; novelty unknown. |

Targeted searches included `Reed Solomon low degree Boolean approximation
distance`, `constraint satisfaction algebraic degree approximation Reed
Muller`, and `Short PCPs with projection queries degree approximation`.
The source branch also searched closure and 3CNF gate-encoding terms.
Results concerned several different notions: real/Fourier low-degree
heuristics, Reed--Muller correction, MAX-CSP approximation, and PCP
proximity. Their names do not establish this proposed source-to-full-proof
converse. No exact prior statement of the present combined tradeoff was
verified in this bounded search; that is not evidence of novelty.

The counting bound in degree-cost.md is the inherited Viola TR20-015
revision 5, Theorem 12 invocation recorded in 051. The statement and its
coefficient-construction proof passage on printed pp. 12--13 were reopened
this session; no new algorithm or independent reconstruction is claimed.
The distinction between source
error, source clause failure, full raw failure V/N and uniform full-clause
failure V/(MN) is preserved in every deduction.
