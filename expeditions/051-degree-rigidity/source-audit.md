# Primary-source boundary and internal audit

Session: December 2, 2026. Repository predecessor:
`7789df43ae3664d577f28e67d92bc258864bbd6b`.
Role: source auditor and constructive critic, same model as the research
lead. This is internal research, not external independent acceptance.

## Primary passages reopened

| Primary source | Location inspected | Narrow fact used |
| --- | --- | --- |
| Ben-Sasson and Viola, [Short PCPs with projection queries, ECCC TR14-017](https://eccc.weizmann.ac.il/report/2014/017/download/) | Theorem 2.2, printed pp. 6--7; proof of Theorem 1.5, pp. 8--9; Section 5.2, equations (2)--(5) and Claims 5.3--5.5, pp. 14--16 | Source clauses use one assignment with XOR-shifted addresses after fixing beta. The source domain is `H1 direct-sum H2`. The exact lower-bound application enumerates beta. |
| Emanuele Viola, [New lower bounds for probabilistic degree and AC0 with parity gates, TR20-015 revision 5](https://eccc.weizmann.ac.il/report/2020/015/revision/5/download/) | Theorem 12 and proof, printed pp. 12--13 | An explicitly represented degree-`D` GF(2) polynomial on `m` variables has its number of ones computed in time `2^(m-Omega(m/D)+O(log m))`; constants are handled separately. |

The source PDFs were retrieved anew through the web tool, including the
Theorem 2.2 statement and Section 3 counting comparison. Relevant retrieval
references were `turn342822728view0`, `turn316787232view0`, and
`turn389907360view0`; these are session provenance, not permanent URLs.
The stable URLs and printed page locations above are the reproducible
citations. No paper text is copied verbatim here.

## Indexing audit

The text introducing equation (2) prints `beta in H1`. This is inconsistent
with the surrounding dimensions. Theorem 2.2 gives beta `ell2` bits; the
displayed variable-index set `J`, Claim 5.3, equation (4), and Claim 5.5 put
beta in `H2`. The audit uses those mutually consistent statements and does
not move beta into `H1`. The source residual is a product of the three
`Yi-b_i(beta)` terms. In characteristic two subtraction is addition.

Source `H0` is the domain of the full Boolean assignment. The extra coset
used to enforce Boolean range belongs to the arithmetization domain `H`,
not a second set of source assignment bits. Compiler gate rows, seed pins,
unused normalized rows, and later address padding are not silently added
to or removed from `Delta_d`.

## What is reconstructed and what is derived here

The fixed-XOR interface and beta enumeration are existing source features.
Theorem 12's counting bound is also existing work. The Boolean
minimum-support lemma is the standard elementary Reed--Muller argument.

The following are written deductions made in this expedition, with no
priority claim: the `3d-2` degree bound for the product of three shifted
copies of the same source polynomial; the explicit family attaining both
that degree and its minimum support; the per-beta incidence proof of the
source exactness threshold; the resulting gap in the minimum over all
satisfying assignments; and the precise comparison with the complete
compiler. They are not represented as theorem statements from either
primary paper. A limited source check is insufficient to declare them new.

## Attacks and corrections

1. **A needless factor B.** The initial global-incidence derivation used
   `W<=3B|E|` before selecting an offending beta, losing an extra `B` in
   the threshold. The corrected proof first fixes that beta and uses
   `W_beta<=3|E|`. The global inequality remains valid for its separately
   named objective.
2. **One polynomial versus three.** The `3d-2` reduction uses finite
   differences of one shared `p`. It is not a generic improvement for
   three unrelated low-degree proof rows.
3. **Degree versus support sharpness.** The preliminary family
   `p=M0+aM1+bM2` attains the degree bound for `d>=2`, but has excess
   support. The repaired `p=M0+a(1+M1)+b(1+M2)` has residual exactly
   `M0 M1 M2`, including `d=1`. Neither family proves sharpness of the
   source-distance constant or an obstruction for all complete proofs.
4. **Coordinate collapse.** Replacing a source translation by a constant
   query destroys injectivity. The preserved mutant has a degree-zero
   guess one bit away from a satisfying assignment, yet fails every
   clause. The valid source maps do not permit that replacement.
5. **All witnesses.** A selected satisfying assignment can be complicated
   solely on unconstrained source sites while a constant satisfying
   assignment also exists. The finite controls take the minimum over all
   satisfying assignments; a hard selected witness is not used as a lower
   bound on that minimum.
6. **Source failure is not full failure.** The direct source upper bound
   cannot be substituted into the recursive verifier's raw `V` or its
   uniform `V/(MN)`. The actual compiler and its NO-gap still matter.
7. **Counting descriptions.** Dense degree-growing polynomials have
   subexponential, potentially nonpolynomial descriptions. The explicit
   unary simulation can charge that cost; the abstract BV14 class theorem
   cannot simply have its description requirement omitted.

## Mathematical decision

The exactness region is useful because it resolves a subset of the proposed
approximate-source problem: there, the approximation is itself a valid
assignment and the existing exact bridge applies. At degree on the order
of `k/log k`, its precision is exponentially small in that degree. The
inverse-polynomial robust-converse question outside this region therefore
remains open. This note supports a scoped structural result and an explicit
limitation, not a new general hardness or barrier-escape claim.
