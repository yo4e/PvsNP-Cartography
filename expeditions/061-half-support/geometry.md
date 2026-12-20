# Quadratic Boolean subspaces with at most half support

This document classifies binary subspaces of quadratic Boolean functions whose
union of supports occupies at most half of the cube. Affine shifts are allowed
throughout. The proof is independent of any enumeration.

## 1. Statement and normal forms

Let \(V=\mathbb F_2^n\), let \(C\leq {\rm RM}(2,n)\) have dimension \(r\geq3\),
and put
\[
 S(C)=\bigcup_{f\in C}\{x:f(x)=1\}.
\]
Assume \(|S(C)|\leq2^{n-1}\). Two such spaces are equivalent when an invertible
affine change of the input variables carries one to the other; changing a
basis of \(C\) does not change the space.

**Theorem.** Exactly the following four types occur. Variables not displayed
are unused. Weight multiplicities exclude the zero word.

| Type | A basis after an affine change | Range | Support density | Nonzero word weights, as densities |
| --- | --- | --- | --- | --- |
| A | \(x_1x_2,\ldots,x_1x_{r+1}\) | \(3\leq r\leq n-1\) | \(1/2-2^{-r-1}\) | \(2^r-1\) words of weight \(1/4\) |
| B | \(x_1,x_1x_2,\ldots,x_1x_r\) | \(3\leq r\leq n\) | \(1/2\) | \(2^r-2\) words of weight \(1/4\), one of weight \(1/2\) |
| C | \(x_1x_2,x_1x_3,x_2x_3\) | \(r=3,\ n\geq3\) | \(1/2\) | Six words of weight \(1/4\), one of weight \(1/2\) |
| D | \(x_1x_2,x_3x_4,x_1x_3\) | \(r=3,\ n\geq4\) | \(1/2\) | Five words of weight \(1/4\), two of weight \(3/8\) |

Types A and B have support whose affine span is a hyperplane. Types C and D
have support whose affine span is all of \(V\). Consequently:

- If \(r\geq4\), every word of \(C\) is supported in one common affine
  hyperplane.
- If \(|S(C)|<2^{n-1}\), type A is the only possibility, even when \(r=3\).
- Always \(r\leq n\).
- A balanced word in this classification need not be affine: the exceptional
  balanced word in type C is genuinely quadratic.

The hypotheses impose no condition at a distinguished input, and no condition
on affine shifts of the individual functions.

## 2. The excess budget and minimum words

Write \(Q=2^{n-2}\). We may assume \(n\geq3\): functions supported on at most
\(2^{n-1}\leq2\) points cannot span a space of dimension at least three when
\(n\leq2\).

The quadratic normal form gives the following facts. A nonzero Boolean
function of degree at most two has weight at least \(Q\). Weight \(Q\) occurs
exactly for the indicator of a codimension-two affine flat. Every other
nonzero function has weight at least \(3Q/2\), provided its weight is at most
\(2Q\).

For completeness, let the alternating polar form of a quadratic have rank
\(2t\). After a linear change its quadratic part is
\(\sum_{i=1}^t u_i v_i\). If the remaining linear part is nonzero on the
radical, the function is balanced. Otherwise translations of the paired
variables absorb their linear terms, and the weight is
\(2^{n-1}\pm2^{n-t-1}\). The smallest case is \(t=1\) with the minus sign,
and its indicator factors as a product of two affine forms with independent
linear parts. The next possible smaller-than-half weight is at least
\(3\cdot2^{n-3}=3Q/2\). Nonconstant affine functions are balanced. This argument
also covers dimensions where a particular listed weight cannot occur.

Call a nonzero word **minimum** if its weight is \(Q\), and **exceptional**
otherwise. At each point of \(S(C)\), precisely \(2^{r-1}\) words of \(C\)
take the value one. Hence
\[
 \sum_{0\ne f\in C}{\rm wt}(f)=2^{r-1}|S(C)|\leq2^rQ.
\]
Subtracting the baseline \(Q(2^r-1)\) leaves at most \(Q\) of excess weight.
Each exceptional word consumes at least \(Q/2\). Therefore there are at most
two exceptional words. If there are two, both have weight \(3Q/2\) and the
union has exactly half support.

This deduction does not assume that the only quadratic weights are
\(Q,3Q/2,2Q\). Higher-dimensional quadratics can have other weights; the
classification below rules them out in the present subspaces.

There are at least \(2^r-3>2^{r-1}-1\) minimum words. They therefore generate
\(C\), since a proper linear subspace contains at most \(2^{r-1}-1\) nonzero
words.

For a minimum word \(f=1_A\), write \(U_A\leq V^*\) for the two-dimensional
normal space of the affine flat \(A\). If \(f,g,f+g\) are all minimum, then
\[
 |A\cap B|=Q/2.
\]
Thus \(U_A\) and \(U_B\) meet in a line, and the affine equations on that
common line are compatible.

## 3. A transverse pair forces the cross exception

Suppose two minimum words \(f=1_A\), \(g=1_B\) have
\(U_A\cap U_B=0\). Their four defining affine equations are independent, so
\[
 |A\cap B|=Q/4,\qquad {\rm wt}(f+g)=3Q/2.
\]
The word \(f+g\) is exceptional, leaving room for at most one other exceptional
word in the entire code.

Consider any coset outside \(\langle f,g\rangle\). At least three of its four
words are minimum. In a square with directions \(f,g\), one can therefore
choose a vertex \(h\) so that \(h,h+f,h+g\) are all minimum. Put
\(H={\rm supp}(h)\).

The preceding intersection calculation says that \(U_H\) meets \(U_A\) and
\(U_B\) in lines, with compatible affine constants. These lines are distinct
because \(U_A\cap U_B=0\), and they span \(U_H\). Thus \(H\) is a cross flat:
one of its equations comes from \(A\), the other from \(B\), and their
constants agree with the corresponding equations. In particular,
\(A\cap B\subseteq H\).

The three pair intersections have sizes
\[
 |A\cap B|=Q/4,\qquad |A\cap H|=|B\cap H|=Q/2,
\]
and the triple intersection has size \(Q/4\). The parity inclusion-exclusion
identity gives
\[
\begin{aligned}
 {\rm wt}(f+g+h)
 &=3Q-2(Q/4+Q/2+Q/2)+4(Q/4)\\
 &=3Q/2.
\end{aligned}
\]
Every outside coset therefore contains its own exceptional word. Since only
one such word remains available, there is at most one outside coset. As
\(r\geq3\), this forces \(r=3\).

Choose the compatible equation from \(A\) as the first factor of \(f\), and
the compatible equation from \(B\) as the first factor of \(g\). An affine
coordinate change now gives
\[
 f=x_1x_2,\qquad g=x_3x_4,\qquad h=x_1x_3.
\]
This is type D. The two exceptional words are \(f+g\) and \(f+g+h\); the other
five nonzero words are minimum. Their total weight also shows directly that
the union has half support.

## 4. Pairwise intersecting normal planes

Assume there is no transverse pair of minimum words. Their normal planes
then meet pairwise in at least a line.

**Plane lemma.** A family of two-dimensional linear subspaces with pairwise
nonzero intersections either shares a common line or lies in a common
three-dimensional subspace.

If all planes are equal, the first alternative holds. Otherwise choose
distinct planes \(U_1,U_2\), and put \(L=U_1\cap U_2\),
\(W=U_1+U_2\). If every plane contains \(L\), we are done. If a plane \(T\)
does not contain \(L\), its intersection lines with \(U_1,U_2\) are distinct,
so \(T\subseteq W\). A plane \(Z\) not contained in \(W\) would have
\(\dim(Z\cap W)\leq1\). Its nonzero intersections with \(U_1,U_2,T\) would
then have to be the same line, contradicting
\(U_1\cap U_2\cap T=0\). Hence every plane lies in \(W\).

### Common line: the affine constants agree

Suppose all minimum normal planes contain the same nonzero form \(\ell\).
Every minimum flat lies wholly in one of the hyperplanes \(\ell=0\) and
\(\ell=1\).

If minimum flats \(A,B\) occur on opposite sides, they are disjoint. Since
they each have size \(Q\), the support budget forces \(S(C)=A\cup B\).
Any other minimum flat on the side of \(A\) is contained in \(A\), and has
the same cardinality, so it equals \(A\); likewise on the side of \(B\).
There could then be at most two minimum words, contrary to the lower bound
\(2^r-3\geq5\).

All minimum words are therefore supported on the same affine hyperplane.
They generate \(C\), so every word has that property. This step is what
settles arbitrary affine shifts; a common direction alone would not settle
them.

### Common three-space: the triangle exception

If all minimum normal planes lie in a three-dimensional space \(W\leq V^*\),
each minimum word depends on only three linear coordinates spanning \(W\).
Since these words generate \(C\), the whole code descends to three bits.

Let \(T\subseteq\mathbb F_2^3\) be its union of supports after descent. The
original support bound gives \(|T|\leq4\). Every degree-at-most-two function
on three bits has even truth-table parity, because its cubic algebraic
normal form coefficient is zero. Consequently the space of such functions
supported on \(T\) has dimension at most \(|T|-1\leq3\).

We must have \(r=3\), \(|T|=4\), and the descended code is exactly the
three-dimensional even-weight code on \(T\). A four-point set in
\(\mathbb F_2^3\) is either an affine plane or an affinely independent
tetrahedron. In the former case its preimage is an affine hyperplane in
\(V\). In the latter case an affine change carries \(T\) to
\[
 \{110,101,011,111\}.
\]
The even-weight code on these four vertices is generated by
\(x_1x_2,x_1x_3,x_2x_3\). This is type C. Six nonzero words select two of the
four vertices and are minimum; the seventh selects all four and is balanced.

## 5. Completing the common-hyperplane case

Suppose \(C\) is supported in an affine hyperplane. Choose coordinates making
that hyperplane \(x_1=1\), and write \(z=(x_2,\ldots,x_n)\). The unique
squarefree representation of a quadratic function has the form
\[
 f(x_1,z)=f_0(z)+x_1f_1(z).
\]
Vanishing when \(x_1=0\) forces \(f_0=0\), while the degree bound makes
\(f_1\) affine. Thus
\[
 C=x_1 A,\qquad A\leq{\rm RM}(1,n-1),\qquad\dim A=r.
\]

If \(1\in A\), choose it as one basis vector. The other \(r-1\) basis
vectors have independent linear parts, so an affine coordinate change on
the hyperplane gives
\[
 A=\langle1,x_2,\ldots,x_r\rangle.
\]
This yields type B and requires \(r\leq n\).

If \(1\notin A\), taking the linear part is injective on \(A\). Its \(r\)
independent linear forms have a simultaneous affine zero; a translation
kills their constants. Extending them to coordinates gives
\[
 A=\langle x_2,\ldots,x_{r+1}\rangle.
\]
This yields type A and requires \(r\leq n-1\). Its support is the hyperplane
\(x_1=1\) with the affine subspace
\(x_2=\cdots=x_{r+1}=0\) removed, giving
\[
 |S(C)|=2^{n-1}-2^{n-r-1}.
\]
This completes the classification.

## 6. Polar forms, distinction of the exceptions, and checks

For a quadratic \(f\), use the alternating polar form
\[
 B_f(u,v)=f(u+v)+f(u)+f(v)+f(0).
\]
Its rank is invariant under invertible affine changes of the domain.
The representative polar forms can be written using exterior notation.

| Type | Polar forms | Polar ranks of nonzero words |
| --- | --- | --- |
| A | \(e_1\wedge v\), \(0\ne v\in\langle e_2,\ldots,e_{r+1}\rangle\) | All rank two |
| B | \(e_1\wedge v\), with the single affine word \(x_1\) having zero polar form | One rank zero; all others rank two |
| C | The entire three-dimensional space \(\bigwedge^2\langle e_1,e_2,e_3\rangle\) | All rank two |
| D | \(\langle e_1\wedge e_2,e_3\wedge e_4,e_1\wedge e_3\rangle\) | Five rank two; two rank four |

For type D, the two forms with both \(e_1\wedge e_2\) and
\(e_3\wedge e_4\) present have rank four, whether or not
\(e_1\wedge e_3\) is present. The rank-four forms correspond exactly to the
two weight-\(3/8\) words.

In type C the balanced word is
\[
 x_1x_2+x_1x_3+x_2x_3.
\]
It has polar rank two and is not affine. Thus its weight distribution agrees
with type B at \(r=3\), but its polar rank distribution distinguishes the two.

The support of type C is an affinely spanning tetrahedron in its three active
coordinates. For type D the five supported points
\[
 (1,1,0,0),\ (1,1,1,0),\ (1,1,0,1),\
 (1,0,1,0),\ (0,0,1,1)
\]
are affinely independent. Unused coordinates give a Cartesian product with a
full cube, so both exceptional supports span the full ambient affine space.
Types A and B span precisely their common hyperplane: type A occupies more
than half of that hyperplane, and type B occupies all of it.

The [finite census](census.md) checks the two exceptional support
orbits in dimensions up to five. The polar ranks above follow directly
from the displayed matrices. No proof-assistant verification is claimed.

## 7. Scope and relation to known geometry

The proof covers ranks at least three. It makes no classification claim for
ranks one or two, whose support geometry can be more varied. The threshold
\(r=4\) for forcing a common affine hyperplane is sharp, as both exceptional
rank-three spaces show.

The plane lemma is the elementary star/triangle geometry underlying
decomposable exterior subspaces. For a general structure theorem in exterior
algebras, see Ghorpade, Patil, and Pillai,
[Decomposable Subspaces, Linear Sections of Grassmann Varieties, and Higher
Weights of Grassmann Codes](https://www.math.iitb.ac.in/~srg/preprints/DecomposableSubspaces.pdf),
Section 2, Theorem 6. That theorem does not by itself supply the affine
support classification proved here: the excess-weight argument and the
compatibility of affine constants remain part of the present proof.
No priority or novelty claim is made.
