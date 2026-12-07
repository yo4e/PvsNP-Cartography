# December 7 approval / December 8, 2026 JST

The exploratory calculations compared a leading-exponent root bound, cyclotomic mask enumeration, heterogeneous trace constructions, and unrestricted syndrome decoding. A second pass attacked the zero convention, normalization, spectrum at the first nonzero degree, and whether a zero flag can introduce additional errors. The degree k−1 joint endpoint and the coset argument separate these cases. Every all-size bound in the [conclusion](conclusion.md) has a written derivation. None was promoted on the basis of finite computation.

Run each script with Python 3 from this directory. It emits deterministic JSON on standard output. Normal and optimized runs must produce the same archived bytes. All checks use explicit exceptions that remain active under optimization. There are no sampled confidence intervals.

| Run | Output | What was checked |
| --- | --- | --- |
| [check_lower.py](check_lower.py) | [lower-results.json](lower-results.json) | All nonempty supports through four bits, rotation and root-bound controls, and norm spectra at four named dimensions. |
| [check_construction.py](check_construction.py) | [construction-results.json](construction-results.json) | Schedule optimization against 40 exhaustive small cases, 1,280 coefficient tuples, flat erasures and the family of 3-power subgroups. |
| [check_frontier.py](check_frontier.py) | [frontier-results.json](frontier-results.json) | Full allowed mask codes at ten parameter pairs, independent small-mask histograms, endpoint trace frames and finite clique exclusions. |
| [check_unrestricted.py](check_unrestricted.py) | [unrestricted-results.json](unrestricted-results.json) | Off-zero flat sums, explicit affine-basis corrections, trace syndromes, multiplicative rescalings, and direct exhaustive small-degree distances. |
| [check_joint.py](check_joint.py) | [joint-results.json](joint-results.json) | Exact joint and inverse-only optima in fields with 2–4 bits, an independent pinned linear-pair scan, and single-coset support criteria through five bits. |
| [check_cosets.py](check_cosets.py) | [cosets-results.json](cosets-results.json) | Reduced two-coset conditions against the full joint syndrome, and both field polynomials for the GF(256) ten-miss construction. |

No unbounded exhaustive computation, external mathematical review or proof-assistant verification is claimed. The published commit and fresh-checkout replay are recorded on [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40). The older full-proof bound and its deterministic construction remain the reference for downstream complexity costs.
