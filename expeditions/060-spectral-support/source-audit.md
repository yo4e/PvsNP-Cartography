# Sources and scope: output rank, support and reciprocal spectra

Status: targeted primary-source audit and same-model internal mathematical
review. The reviewer shares the prior session context and received the
developing claims from the research lead; this is not external review or an
independent proof kernel. Novelty of the weighted conclusions remains unknown.

The useful distinction for this expedition is between a classical coefficient
gap mechanism and its application to the weighted reciprocal cost. Ordinary
Reed–Muller support bounds constrain output rank, but do not by themselves
preserve the forbidden exponent positions of the inverse problem.

## Primary sources actually inspected

### 1. Subspace vanishing polynomials

Eli Ben-Sasson, Tuvi Etzion, Ariel Gabizon and Netanel Raviv,
*Subspace Polynomials and Cyclic Subspace Codes*, arXiv:1404.7739v3,
12 April 2015. [Author preprint, Section II, Definition 2 and Lemma 1,
printed p. 3](https://arxiv.org/pdf/1404.7739#page=3).

For a binary subspace V of dimension r inside a finite field, the product
over its elements is a monic linearized polynomial

    L_V(Z) = product_(v in V) (Z+v) = sum_(j=0)^r ell_j Z^(2^j),
    ell_r = 1,                       ell_0 != 0.

The source identifies these polynomials with monic linearized polynomials
that split into distinct roots in the field. These are classical ingredients,
not an output-rank theorem first established here. The coefficient of Z is
nonzero because zero is a simple root. No subfield hypothesis on V is needed.

### 2. A close predecessor for the coefficient gap

Eli Ben-Sasson and Swastik Kopparty, *Affine Dispersers from Subspace
Polynomials*, 12 March 2010 preprint,
[ECCC TR10-044](https://eccc.weizmann.ac.il/report/2010/044/),
[author PDF, Lemma 3.10, printed p. 13](https://www.math.toronto.edu/swastik/affine-disperser.pdf#page=14).

Lemma 3.10(1) says that the linearized image-subspace polynomial of a
d-dimensional subspace of GF(p^n) has a nonzero coefficient in every cyclic
block of d coefficient positions. Its proof uses Frobenius rotation and the
root bound. Lemma 3.6 supplies the degree-p^d vanishing polynomial; Claim 3.9
records the rotated coefficient formula.

Part (2) rules out most blocks of d−1 zeros when the image is contained in
no scalar multiple of a proper subfield. It concerns the specified
image-subspace polynomial and excludes its canonical top zero block. This
stronger statement is not imported for arbitrary nonlinear seeds.

The basic gap principle therefore has a direct antecedent. The orbitwise
nonlinear extension and the weighted reciprocal inequality need the additional
argument below; the paper is not cited as stating that inequality.

### 3. Boolean representations, minimum weight and quadratics

Claude Carlet, *Boolean Functions for Cryptography and Coding Theory*,
[author monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf).
The inspected statements are Section 2.2, printed pp. 59–63, Proposition 6;
Theorems 7–8, printed pp. 176–177; and Proposition 55, printed p. 194.

Canonical univariate degree is below the field size. Boolean coefficients
satisfy c_(2e)=c_e^2, with positive indices reduced modulo 2^b−1; the endpoint
2^b−1 is separate from the constant coefficient. Proposition 6 identifies
Boolean degree with maximum binary exponent weight. Theorem 7 gives minimum
support 2^(b−d), and Theorem 8 identifies equality supports as affine flats.
For a quadratic of polar rank 2t, Proposition 55 gives either balanced weight
or weight 2^(b−1) plus or minus 2^(b−t−1).

These facts concern ordinary Boolean degree. They do not assert preservation
of the trailing-zero part of the reciprocal cost under binary projection.

Section 6.1.13, [printed p. 229](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=229), gives the nondegenerate quadratic normal
form. [Printed p. 247](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf#page=247) explicitly lists Tr_h(c x^(2^h+1)), with nonzero
c in GF(2^h), as a quadratic Niho bent family on GF(2^(2h)).

### 4. Generalized Reed–Muller weights

Petra Heijnen and Ruud Pellikaan, *Generalized Hamming weights of q-ary
Reed-Muller codes* (1998),
[Theorem 5.10, author PDF p. 22](https://ruudp.win.tue.nl/paper/29.pdf#page=22),
[DOI](https://doi.org/10.1109/18.651015).

For binary RM(d,b), write d_r for the minimum union of supports of an
r-dimensional binary subcode. The theorem specializes to

    d_r = 1 + the r-th smallest integer j in [0,2^b−1]
              whose binary weight is at least b−d.

It applies for 0<=d<=b and 1<=r<=sum_(i=0)^d binom(b,i). Wei's 1991
binary result is a predecessor; the exact statement inspected here is
Heijnen–Pellikaan's.

## The component-code reduction and its limits

For degree-d R, let V span its values and r=dim V. Functionals on V give
an r-dimensional component code L inside RM(d,b), whose support is supp R:
a functional vanishing on every output vanishes on V.

Consequently the generalized-weight theorem gives |supp R|>=d_r. In
particular,

    |supp R| <= 2^(b−s)
        implies r <= sum_(i=0)^(d−s) binom(b−s,i).

Count j<2^(b−s) of weight at least b−d; an empty sum is zero. Thus d=s
forces r<=1, while d=s+1 gives r<=b−s+1. RM(2,5)'s first five weights
are 8,12,14,15,16, permitting every output rank up to five at support sixteen.

A separate elementary identity, already used in 059, is

    sum_(f in L, f != 0) wt(f) = 2^(r−1) |supp R|.

Each nonzero output is detected by exactly half of V*. Combining this
identity with minimum nonzero support yields

    |supp R| >= (2−2^(1−r)) 2^(b−d).

The scalar components can fill Frobenius rotations of the original exponent
set. Applying a generalized-weight theorem directly to the smaller weighted
exponent set would require a separate code inclusion, which is not supplied
by this reduction. An r-dimensional output span also need not be a subfield:
one cannot replace L_V by Z^(2^r)+Z without that extra algebraic hypothesis.

## Audit of the weighted projection deduction

Use the setting of [058](../058-weighted-norm/spectrum.md):
E=GF(2^b) is contained in F=GF(2^(ab)), a,b>=2, G:E->F, and G(0)=0.
For nonzero G let

    C_a(G) = max_(c_e != 0) [a wt_2(e)+v_2(e)−1],
    G(Y) = sum_(e=1)^(2^b−1) c_e Y^e.

Here r is the dimension of the binary span of the values of G, not a
claimed linearity of the map G. The following argument was checked from
the developing claim; it is a written deduction, not an additional theorem
quoted from the sources.

Since L_V(G)=0 on E, comparison in F[Y]/(Y^(2^b)−Y) gives

    sum_(j=0)^r ell_j c_(tau^(−j)(e))^(2^j) = 0,

where tau doubles a positive exponent modulo 2^b−1, retaining 2^b−1 as
the positive endpoint. If r consecutive coefficients of an active tau-orbit
vanished, this equation, with ell_r=1, would force the preceding coefficient
to vanish. Repetition would erase the entire orbit. Short orbits cause no
exception: a block at least as long as the orbit already contains every
position.

A binary-linear projection has a linearized representation on F, so its
positive exponent support stays within the union of the active tau-orbits
of G. For a projected exponent with weight w and z trailing zeros, if
z>=r−1, the r backward rotations have trailing-zero counts
z,z−1,...,z−r+1. One is active in G. If z<r−1, any active position in
that orbit suffices. In both cases the resulting bound is

    C_a(lambda o G) <= C_a(G)+r−1

whenever lambda o G is nonzero. The all-zero seed or projection is handled
separately. This proof does not replace arbitrary error sets by complete
norm covers; that passage retains precisely the averaging hypothesis of 058.

For reciprocal approximation choose a fixed lambda with lambda(1)=1.
It preserves every old success. Any nonempty success set also ensures that
the projection is nonzero. The identity G=1+R gives equal output spans for
G and R once G(0)=0 and G takes the value one somewhere. Without a success,
those two span dimensions must not be identified automatically.

## Flat components, independent amplitudes and the density consequence

For a nonempty codimension-h affine flat A, 1<=h<=b, its indicator has
Boolean degree h. Its canonical univariate polynomial has degree exactly
2^b−2^(b−h): the root bound gives the lower inequality, while binary degree
h gives the upper inequality. Adding the value at zero changes no positive
coefficient. Thus the pinned function f=1_A+1_A(0) has exact cost

    C_a(f) = (a−1)h+b−1.

If lambda R=1_A, then lambda G=f, even when lambda(1)=0. The projection
bound therefore gives C_a(G)>=(a−1)h+b−r.

For R=sum_(i=1)^t alpha_i 1_(A_i) with binary-independent amplitudes,
a functional can isolate each indicator. Provided R(0)=1, the span of G
has dimension at most t, giving

    C_a(G) >= (a−1) max_i codim(A_i)+b−t.

Independence of the amplitudes does not require independence of all the
input factors across the flats. It also does not by itself make the output
span dimension equal to t: the indicator functions may be dependent.

The amplitude assumption is material. Let A_0,A_1 be the two parallel
codimension-h halves of a codimension-(h−1) flat W containing zero, with
h>=2, and give both amplitude one. Then R=1_W and G=1+R is nonzero and
pinned. Its exact cost is (a−1)(h−1)+b−1. An unconditional t=2 version
would demand (a−1)h+b−2, larger by a−2 when a>=3. The component-isolation
step fails because the two amplitudes are equal.

For the precision consequence, suppose the nonzero seed miss count is at
most (2^b−1)2^(−s), with 1<=s<=b. After the projection fixing one, the
root count forces s leading ones in a nonzero exponent. If its weight is
w, put t=w−s+1. At most t cyclic gaps hold its b−w zeros. The argument
from [056](../056-reciprocal-density/lower.md), now with the norm cost,
therefore gives the lower bound

    B = a(s−1)−2 + min_(1<=t<=b−s+1)
                         [a t+ceil((b−s+1)/t)],
    C_a(G)+r >= B+1.

This is a support-sensitive lower bound, not a claimed formula for the
unrestricted Boolean optimum. The flat-component argument above requires an
actual scalar flat component; 059's failed rank-two classification cannot
supply one universally.

## Stronger quadratic product bound: separate audit

The research lead subsequently supplied a stronger statement specifically
for quadratic seeds. Suppose G is a field-valued binary-affine function
plus t products alpha_i ell_i m_i, with nonzero alpha_i and binary-valued
affine factors. If its quadratic part is nonzero, the proposed bound is

    C_a(G) >= max(2a−1, 2a+b−t−2).

This statement allows all dependencies among amplitudes and input forms.
It does not use the output-rank projection lemma.

The checked proof writes the 2t linear parts as traces with coefficients
beta_j in E. The product coefficients define a nondegenerate alternating
form B on F^(2t), with one alpha_i block per product. If the beta_j have
binary span dimension d, any m consecutive Moore rows
v_j=(beta_l^(2^j)) have rank min(m,d), including over F. This rank statement
also follows directly from the root bound for a nonzero linearized
polynomial vanishing on their binary span.

For t<=b−1 take the t+1 rows with indices b−t−1 through b−1. If all
pairings vanished, d>t would contradict the maximal isotropic dimension t.
If d<=t, these rows already span the span of every row; vanishing on them
would therefore eliminate all quadratic coefficients. A surviving pair
p<q has p>=b−t−1 and gives cost at least 2a+b−t−2. For t>=b the
generic nonzero-quadratic bound 2a−1 suffices. No gap was found in this
deficient-rank case, which is the extra step beyond the independent-factor
argument in 058.

Both qualifications matter. A squared nonzero binary linear form is linear and
has cost a+b−2, violating the t=1 quadratic bound. If factors may instead
be field-valued binary-linear maps, Y times Y^2 gives Y^3 with cost 2a−1,
contradicting that bound whenever b>2.

### Known sharp control

Take b=2h and G(y)=Tr_(GF(2^h)/GF(2))(c y^(2^h+1)), c!=0 in GF(2^h).
This is precisely the known family identified in Carlet, not a new
construction. Its h nonzero exponent positions are
2^j+2^(h+j), 0<=j<h, so direct substitution in the reciprocal spectrum
gives C_a(G)=2a+h−2. The norm fibers give exactly
2^(h−1)(2^h+1) successful seed inputs. The polar form is nondegenerate,
hence the standard normal form supplies h binary products plus an affine
term. Thus the product bound is attained at t=h.

The associated flag has degree 2a. For h>=2 it fits the same inverse cap;
for h=1 the inverse degree is 2a−1 and the flag needs the extra degree.
The latter is sharpness of the inverse product bound, not common-degree
attainment at 2a−1.

## Disposition

The linearized vanisher, the basic coefficient-gap phenomenon, Boolean
Frobenius closure, quadratic weight formula and generalized Reed–Muller
weights are established prior mathematics. The weighted projection and its
flat-component consequences are application deductions whose novelty remains
unknown. The targeted search found no inspected source stating those exact
weighted conclusions; this is not evidence of absence from the literature.

The three-product construction from 059 is consistent with the bound:
a=2, b=5, three products give C_a(G)>=4, attained there. The stronger
quadratic statement also excludes keeping a fixed product budget and degree
cap while increasing b, even with dependent amplitudes. Growing product
budgets and different higher-degree constructions remain open. The known
norm–trace control explains why product count must remain in the statement.
Neither the sources nor this review supplies a P-versus-NP consequence or
new Lean verification.
