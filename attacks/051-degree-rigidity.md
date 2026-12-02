# Internal attack: degree rigidity, source exactness, and fixed-root repair

Date: December 2, 2026 JST. Predecessor inspected:
`7789df43ae3664d577f28e67d92bc258864bbd6b`.

## Identity and independence boundary

This report is by the same-model adversarial/exploratory branch, integrated
by the research lead. The branch initially read the repository contract,
research protocol, direction, bibliography/barriers, and the relevant
038/049/050 arguments. It derived the additive-difference rigidity idea
before reading the lead's new finite checker. It subsequently received the
source-incidence observation from the other branches and read the combined
drafts and programs.

The branch is an author of `degree-rigidity.md`; this is an explicit
skeptical pass on its own claim and the sibling claims, not an independent
external mathematical review. The source branch and lead separately
checked the stated primary-source passages. This branch inspected those
source-audit records but did not itself retrieve the papers again. No new
Lean execution or independent proof kernel is involved.

Reviewed new artifacts:

- `expeditions/051-degree-rigidity/degree-rigidity.md` and its checker/result;
- `source-stability.md`, `source-audit.md`, and their checker/result;
- `fixed-root-obstruction.md` and its checker/result;
- the orientation, conclusion, claim ledger and failed-shortcut record.

## 1. Code lemma: the closure premise does real work

**Verdict: no issue found in the stated written lemma.** The argument
applies to an F2-linear translation-stable code over a binary vector
alphabet, using symbol support. A high-degree vector ANF has a nonzero
iterated derivative in D+1 distinct coordinate directions. The low-degree
candidate's derivative vanishes. The remaining derivative is a nonzero
codeword, whose support is covered by 2^(D+1) translates of the error set.
This supplies the integer bound `ceil(s/2^(D+1))` without an algorithmic
decoding assumption.

**Proven defect in a weaker variant: omit translation closure.** The
two-word binary code spanned by `1+1_{z=0}` has nonzero distance N-1,
but the constant-one function is one error away from its degree-k word.
The proposed D=0 conclusion fails for N>=8. The code is linear but is
not translation-stable. The finite checker preserves this mutant.

**Rejected derivative shortcut.** Repeating one direction always gives
`Delta_h Delta_h=0` in characteristic two. The proof selects distinct
coordinate directions from a high ANF monomial; it does not infer low
degree from repeated-direction checks. The same argument works for
vector-valued functions because ANF coefficients live in the binary
output vector space, and a nonzero vector derivative has nonempty symbol
support.

**Boundary audit.** The high-degree premise is impossible for D>=k.
For an RS ordinary cutoff `2^m`, it is already impossible for D>=m.
The exact ceiling simplifies only in the stated power-of-two cutoff
range. Closeness forces degree strictly below the discrete threshold;
the lower-bound alternative includes equality. Optimality is not proved.

## 2. Does the finite RS check test the right objects?

**Verdict: no issue found in the stated finite coverage.**
`check_degree_rigidity.py` uses GF(8), strict ordinary cutoff 4, and
field-valued Boolean-affine candidates. These are different classes:
the Frobenius word X^4 is Boolean-linear but is excluded by the RS cutoff.
The checker explicitly detects this distinction.

The quotient used to reduce enumeration is a legitimate isometry. For
each polynomial `a0+a1 X+a2 X^2+a3 X^3`, its first three terms form a
Boolean-affine RS word. Adding that word permutes the entire candidate
affine space and preserves symbol distance. The program checks the
decomposition for all 4,096 RS words, then compares all seven nonzero
cubic representatives with all 4,096 affine candidates. This covers
every nonaffine RS word in this field, not merely seven isolated cases.

The packed-distance routine counts one mismatch per three-bit field
symbol: only the low bit of each three-bit lane is retained after OR-ing
its three source positions. Cross-lane bits do not enter a retained
position. The direct single-site controls and an inspection of the bit
positions support this claim.

Before reading this checker, the branch independently enumerated the
4,096 affine maps `c0+c1*z0+c2*z1+c3*z2` using direct per-site Python
comparisons against X^3. It obtained the same field table
`[0,1,3,4,5,6,7,2]`, minimum distance 4, and one closest word
`[0,0,4,4,6,6,2,2]`. The repository checker extends this bounded calculation
by the inspected isometry. Its derivative bound is only 2 errors in
this example, so the result also refutes a claim that the bound is
always optimal. This is finite corroboration, not the proof for general k.

## 3. Actual full-proof quantifiers and normalization

**Verdict: no issue found under the inherited 050 rounding hypotheses.**
The new argument starts with an arbitrary shared tuple, not a canonical
proof. Expedition 050 already charges pin and gate errors, obtains
nearby F-code roots and forces the rounded residual to vanish when
`V/N<tau`. The rigidity lemma is applied to the actual F-valued A word
and the rounded A codeword before restricting to H0 or projecting to a
Boolean output. It therefore does not assume that an arbitrary output
projection preserves RS symbol distance.

The decoded low-degree assignment contradicts `D<r_*`, where r_* is
the minimum over all satisfying source assignments. A hard selected
witness is insufficient. Replacing this hypothesis by `D<d_*` would be
invalid: the minimum full-proof degree d_* may exceed source degree
because of the auxiliary computation. The drafts retain this distinction.
The condition is vacuous for D>=ell0, and NO instances are treated
separately because their satisfying-assignment minimum is undefined.

The independent single-clause bound `2^(-min(3D,k))` is also valid.
Every signed clause is fixed; even the public pin tests are fixed unit
clauses with clamped row arguments. There is no extra uncharged seed
variable that would invalidate the D=0 case. Different proof rows need
not share their highest homogeneous component, so the source's stronger
translated-product cancellation cannot be reused for this generic bound.
Taking the maximum of the two valid bounds under `D<r_*` is justified.

Throughout, `V/N` is a sum over clause failure probabilities. The
uniform-clause probability is `V/(MN)` with the actual compiler's M.
This report found no unannounced substitution between those metrics.

## 4. Source exactness: same p, every witness, and the correct type factor

**Verdict: no issue found in the Boolean algebra and incidence proof.**
For a fixed beta, the three literals are translates of one polynomial p
on all H0, including its beta coordinates. Even if a shift changes beta,
the difference of the two global translates has degree at most d-1;
restricting to the chosen beta cannot raise it. Thus, for d>=1,

    f1*f2*f3 = f1*(1+f2+f1)*(1+f3+f1)

has degree at most `3d-2`. The d=0 case is separate. The algebra uses
Boolean idempotence, so it does not improve the field-valued numerator
degree away from H0. The source and full-proof bounds keep that distinction.

For one offending beta, each literal map is injective in alpha and a
source disagreement hits at most three clause occurrences of this type.
Therefore `W_beta<=3|E|`; using a global `3B` charge here would lose an
unnecessary B. The normalization `|H0|=AB` then gives the stated
`2^(-min(t(d),ell1))/(3B)` source-error threshold.

The sharp family `p=M0+a(1+M1)+b(1+M2)` has residual exactly `M0 M1 M2`.
It establishes sharp residual degree and support, including d=1. It does
not show the distance factor 1/(3B) is sharp, nor does it force every
satisfying witness of a complete source to be hard. The draft makes
both limits explicit.

The source checker enumerates all Boolean truth tables, full shifts,
sign triples and alpha/beta splits through three source bits. Its named
whole sources enumerate every satisfying assignment before minimizing
distance; zero-dimensional sources, padding and a complicated but
nonessential chosen witness are covered. The fixed-beta injection mutant
uses a constant address instead of a translation and does fail the
claimed bound, as intended. The separate global-concentration control
shows why a type-count loss remains in a global source-failure bound.

The direct source bound controls W, not the recursive V. The table
distinguishes `W/(AB)`, `W/A`, `V/N` and `V/(MN)`. Exactness below the
threshold invokes the old exact compiler bridge; it does not assert
canonical interpolation is stable for a nonsatisfying approximation.

## 5. A fixed wrong root versus every possible root

**Verdict: no issue found in the all-continuations claim for fixed A.**
The residual is nonzero for every B-code polynomial because its values
on H already contain a failed clause or range constraint. This remains
true when the source instance itself is satisfiable. The argument needs
only that this fixed admissible A restricts to a nonsatisfying source
word; it does not smuggle in a NO-instance hypothesis.

The ordinary-degree estimate `deg(Q_A)<4S` holds for all A below the
strict cutoff S, without a satisfaction premise. Together with the B
cutoff and stated field slack it gives `D_max<N/4`. The nearest-codeword
comparison then charges the outer failure plus translated B-read
distance, while the arbitrary-word B recursion and actual gate/pin
clauses charge that distance. Dishonest auxiliary rows and gates do not
escape the fixed-root floor.

The reciprocal word's degree and its code proximity are different
questions. `Z_H` has constant-rank image J, so its zero-completed inverse
has degree at most dim(J), even though full-field inversion may have
large degree. J need not be a subfield, so the inverse bound cannot be
reduced by one using a subfield analogy. Off-H cancellation still gives
at most `D_max+|H|` agreements with any B-code polynomial. The low-degree
raw reciprocal can therefore remain far from the required code.

The GF(16) program exhausts all 65,536 B-code polynomials, but only a
specified set of 261 arbitrary B words. It includes the range selector,
one genuinely failed source clause, exact nearest-codeword comparison
and the source-predicate root-count margin. Its smaller field does not
meet the 050 quarter-field slack, and the result explicitly records that
fact. It executes no recursive verifier or Boolean gate tuple. The
general continuation theorem depends on the written charging argument,
not on those finite enumerations.

**Rejected strengthening.** This floor does not lower-bound V_D over all
A roots. A different A can encode a satisfying assignment. A B-only repair
is excluded only below the displayed fixed-root floor. The lead was asked
to retain that budget qualification in the summary wording as well as
in the detailed proof.

## 6. Disposition and unchecked claims

The scoped written claims survive this internal attack. Known invalid
shortcuts are preserved in the dated graveyard record: lack of translation
closure; confusion of source and full-field metrics; the inadmissible
exponentially sparse source-spike proposal; arbitrary-row reuse of
same-polynomial cancellation; and promotion of a fixed-A obstruction to
an all-A obstruction.

The general polynomial-loss robust converse remains **open**. No source
family has been supplied here that refutes every allowed constant factor
in `D=O(d+log k)`. Conversely, the source-exactness region supplies no
nonzero-error construction above its degree-dependent threshold. No
claim about novelty, proof-kernel acceptance, unrestricted complexity
lower bounds or independent external acceptance follows from this review.
The completed executions and immutable-file comparisons belong to the
separate evidence record; source inspection alone is not relabeled as
execution or as remote verification.
