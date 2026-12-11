# Can weighted norm fibers improve high-precision inversion?

December 11, 2026 JST, one fresh nightly approval. Parent commit
824bb5bb1c558347606d55c52192030990620672. The required repository
instructions, protocol, barrier map, bibliography, prior-art map,
recent commits and research logs were consulted. The live research
frontier remains [Issue 40](https://github.com/yo4e/PvsNP-Cartography/issues/40);
the independent-review issues 8 and 15 keep their separate roles.

Expedition 057 rules out square-root degree at square-root precision
for polynomially many whole multiplicative error cosets. It also
constructs exponentially many cosets through a finite-field norm and
a small seed subspace, with a polynomial-size description. The next
question is whether allowing arbitrary wrong output values on such
large unions improves their degree, rather than merely their finite
error count.

Let F=GF(2^k), E=GF(2^b), k=ab, a≥2, and let N:F→E be the norm.
For G:E→F with G(0)=0, supply U(0)=0 and U(x)=G(N(x))/x away
from zero. Correct inverse output is equivalent to G(N(x))=1.
The associated Boolean zero flag is also required to be correct on
every good fiber, with its pinned value one at zero. Count the full
norm fibers in an allowed error cover. For a seed failure set S⊂E*
the cover density is |S|/(2^b−1). Arbitrary nonsymmetric words may
have fewer actual errors inside that cover; those metrics remain
distinct.

The exploration separates three questions. First, compute the exact
weighted exponent cost of arbitrary seed values and determine which
projections preserve it. Second, ask whether changing only the values
on the existing subspace failure set can improve the old construction.
Third, search a small nonlinear seed case only where the new bounds
leave a real gap. Written arguments, finite optima and restricted
search failures will be recorded separately. A surviving finite gain
must include both the inverse and its zero flag before it is counted
as a joint improvement.
