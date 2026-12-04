# A shared approximate proof from a public interpolation set

## Statement and normalization

Fix the compiler of [050](../050-uniform-recursive-degree/full-degree-bridge.md). A satisfiable source instance has at least one full honest proof for each satisfying Boolean assignment on its padded domain. Fix any one such assignment w and its canonical full proof. Let N=2^k, M be the number of actual clause occurrences per seed, and L the total number of literal reads in these clauses per seed, including duplicates, clamps and output units. We may take L≤3M. The normalized objective ε=V/N sums failed clause probabilities. A uniform choice among clauses instead gives ε/M.

For an integer 0≤D≤k define

    B(k,D) = sum_{j=0}^D binom(k,j),       q(k,D) = 1-B(k,D)/N.

There is one tuple of shared degree-D Boolean rows with

    ε ≤ L q(k,D),       dist_F(v_A,A_w) ≤ q(k,D).                  (1)

Here A_w is the canonical Reed–Solomon root of the specified w. The second distance counts whole field symbols. In fact the tuple agrees with the entire honest tuple on the same ball in the k-bit address cube. The center can be chosen using only public address multiplicities.

## Interpolation and actual physical reads

For a center c, use translated coordinates z=y+c (XOR). For each distinct physical Boolean row f, compute the ANF of z ↦ f(z+c) and drop terms of degree greater than D. A discarded monomial vanishes whenever wt(z)≤D. Translation back preserves degree. On this ball every bit in every root, every auxiliary word, every gate and every pin has its honest value simultaneously. The tuple uses one polynomial per physical row. Extension to a common k-bit domain ignores unused bits for originally shorter rows; equivalently use the normalized rows on the common seed cube and all of their public read maps as in 050. If a physical row has only a smaller intrinsic address cube, use the projected center and truncate on that smaller cube, then lift by the projection. A k-ball projects into its D-ball under coordinate deletion. More generally one can use independent marginally uniform centers on smaller physical cubes, keeping a common center for all bits of each root word. Use the physical address maps appropriate to that convention.

Let W(y) count all occurrences of reads of y across all actual clause–seed pairs on the common normalized cube, so sum W=LN. A failed clause must have at least one changed literal because the original proof satisfies every clause. Consequently V is at most the sum of W outside the ball. For uniform c every fixed address is outside with probability q. Some center has outside weight at most LNq. All addresses are public and fixed before proof values are supplied. This handles multiplicities, nonsurjective clamps and aliasing. Independence among reads is unnecessary. Uniform source sampling alone would not bound a clamped read. For the marginal-center variant, the outside probability on n≤k intrinsic bits is q(n,min(D,n))≤q(k,D) by coupling. For A use a common k-bit center, so a symbol disagreement has cost at most q without a bit-width factor.

The construction is deterministic given full honest tables. For common domains form W by enumerating the public reads. The outside weights for all centers are the XOR convolution of W with the indicator of wt>D. Two forward and one inverse Walsh–Hadamard transforms give them in O(kN) integer arithmetic operations after enumeration. Integers have O(k+log L) bits up to constant factors. A direct subset Möbius transform takes O(kN) bit operations per supplied Boolean row. One can also find minimizing centers separately by grouping reads by physical domain or root word. Constructing honest tables in the first place is a separate cost. No efficient search for a satisfying assignment is assumed. If q is strictly less than half the relative RS distance ρ=(N−K_A+1)/N, then A_w is the unique nearest RS_A word to v_A by the triangle inequality. Thus (1) can prescribe the source recovered from the root.

## Degree as a function of the source error

For x satisfiable, let Δ_d be the minimum source distance over all degree-d approximations and all satisfying padded assignments, as in [051](../051-degree-rigidity/source-stability.md). Define t(0)=0 and t(d)=3d−2 for d≥1, u=min(t(d),ell1) and θ=2^(−u)/(3J), where J counts source types. The 051 source argument gives Δ_d=0 or Δ_d≥θ.

Let Dθ be the least D with L q(k,D)≤θ. If Δ_d>0, (1) gives V_{Dθ}/N≤Δ_d, and one may start with any satisfying w. If Δ_d=0, 050 supplies a perfect tuple at Φ(d)=max(c_sel+3d,1+d)+max(1,a_A,a_B). A single degree budget working for either branch is min(k,max(Φ(d),Dθ)). When a strict NO gap is desired one may impose Lq≤min(θ,τ/2) in the positive-error branch. This trades additional degrees explicitly, with no inverse gap constant chosen by experiment.

For 0<η≤1 and L≥1, a sufficient degree for Lq≤η is the smaller of k and

    ceil(k/2 + sqrt((k/2) ln(L/η))).

Apply Hoeffding's inequality to the sum of k independent fair bits, or use the exact integer binomial tail. At fixed rates and polynomial template size, the resulting positive-branch degree is k/2+O(sqrt(k(d+log k))) for d=o(k). The formula is a one-sided bound, not the minimum possible verifier degree. It gives loss one on raw ε at a larger degree than the one sought in Issue 40.

## The derivative chain and the prescribed decoding problem

Use the [052 derivative chain](../052-noncanonical-repair/constructive.md), with m alpha bits, b=ceil(log2(4m+1)), J=2^b and k=m+b+s0. Every perfect source or full proof has degree at least m. At d<m, comparison on each i-dimensional fiber of row i>d gives

    (2^(−d)−2^(−m))/J ≤ Δ_d ≤ (2^(−(d−b))−2^(−m))/J     (b≤d<m).     (2)

The lower bound follows because the derivative in all first i directions is one for that satisfying row and zero for any degree-d row. The upper bound uses the explicit canonical truncation from 052. In particular let t=floor(sqrt(m)), d=t+b+1. Choose the binomial tail with Lq≤(2^(−d)−2^(−m))/J. With polynomial L and fixed compiler rates this gives D≤k/2+O(k^(3/4))<m for large m and ε≤Δ_d<τ. In addition q<ρ/2. This works for **every prescribed w** using its own honest proof. On this family every produced tuple has positive failure (perfect would imply source degree ≤D) and its supplied v_A lies outside RS_A (a codeword would round to itself below τ). The construction therefore yields an actual non-codeword root and one continuation in the specified compiler.

Fix the single degree-d candidate q_t with the modified final row in the companion counting argument. For each nearest satisfying w to this q_t define D_req(w) to be the minimum degree of a full tuple with ε≤Δ_d whose A root uniquely rounds to a codeword restricting to w. All minima are finite by the perfect construction. Let D_pres be the maximum of D_req(w) over these nearest w. The upper construction gives D_pres≤k/2+O(k^(3/4)). For the lower bound, if ε≤Δ_d, 050 rounding supplies a codeword at distance ≤κ_A Δ_d<ρ/2 eventually. There are at most 2^(kB(k,D)) choices for the supplied degree-D root. Each can round to at most one satisfying w. The companion classifies all nearest w to q_t, and their number is H·2^(H−1), H=2^(m−t−1). For every fixed η>0, at

    D ≤ k/2 − (1+η) sqrt(k t ln(2)/2)

the proportion of those w with D_req(w)≤D tends to zero. Indeed B(k,D)≤2^k exp(−2(k/2−D)^2/k). Thus kB/H ≤ k·2^(b+s0+1)·2^(−((1+η)^2−1)t)→0. Integer roundings have no effect on this limit. Combining the bounds gives

    D_pres/k → 1/2.

The same leading limit holds for almost all nearest witnesses (with the uniform choice within this finite set), and for any fixed positive polynomial factor in the error budget bounded below by an inverse polynomial; this last variation changes ln(L/η) by O(log k) and still gives κ_A ε<ρ/2. For the displayed theorem the loss is exactly one. Crucially, we have not shown that q_t attains the outer minimization defining Δ_d. The prescribed witness is nearest **to q_t**. Only the proof failure budget is set using Δ_d.

More precisely the upper side also allows D=ceil(k/2+(1+η)sqrt(k t ln(2)/2)) for each fixed η>0 and all sufficiently large m: q≤2^(−(1+η)^2 t), while (2) gives log2(1/Δ_d)=t+O(log k). This matches the leading fraction one half. The two corrections of order sqrt(k t) have opposite signs.

Issue 40 minimizes over proof tuples. Its decoded witness may be chosen freely and need not be nearest to q_t. Therefore the counting lower bound cannot be applied to V_D. The general loss-one construction applies to that minimum as an upper bound. Improving it to O(d+log k) still requires structure.

## Description and verification costs

At D near or above k/2 the universal construction keeps order 2^k coefficients per dense row. Counting the raw clause polynomials with a 3D cap can reach degree k. The subexponential coefficient budget in the 052 ledger at D=O(k/log k) has thus been lost. A proof supplied as an exponential table is sufficient to execute this interpolation, but the construction yields no hierarchy-time improvement. It shows where witness selection could matter: almost all nearest witnesses in one explicit family are inaccessible at the target degree, while the unrestricted minimum could still choose a compressible one.
