# Three and five cosets, with both output conditions enforced

Fix $F=\mathrm{GF}(2^k)$ and a subgroup H of odd order L in $F^*$.
The words are a field-valued U and a Boolean P, both of degree at most D,
with $U(0)=0$, $P(0)=1$. The desired pair at a nonzero x is $(1/x,0)$.
A joint miss means that either output differs. Let $Q=(2^k-1)/L$.

The exact optima below concern pairs satisfying
$U(hx)=U(x)/h$ and $P(hx)=P(x)$ for $h\in H$. For these pairs a coset
either consists entirely of misses or has none. Equivalently they give
the smallest size of a *union of cosets allowed to contain all errors*
for arbitrary pairs, by the averaging argument of 056. A general pair
may have a proper subset of its allowed union as its actual miss set.
The global comparison at k=8 below uses the directly counted actual
errors of the displayed words.

In the following moment formulation assume $0\le D\le k-2$.
For a union with quotient labels $z_i=a_i^L$, the correction to the
inverse on $a_iH$ is $c_i/x$, while the flag is the bit $b_i$. The two
complete reduced systems are

    sum_i c_i z_i^m = 1_[m=0]    (m in J1),     c_i in F,
    sum_i b_i z_i^m = 1_[m=0]    (m in J0),     b_i in {0,1},

where $J_1=\{(j-1)/L:j\equiv1\bmod L,\ \mathrm{wt}_2(j)\le k-D-1\}$
and $J_0=\{j/L:j\equiv0\bmod L,\ \mathrm{wt}_2(j)\le k-D-1\}$.
Both contain zero. The independent binary and field solvers in the
[checker](check_unions.py) solve these exact systems. [056 derivation](../056-reciprocal-density/two-cosets.md)

## An entire family with an exact coset optimum

Take $k=2h$, $h\ge2$, and $H=\mathrm{GF}(2^h)^*$, so
$L=2^h-1$ and $Q=2^h+1$. For $h\le D\le2h-2$ put

    A = 2^(2h-D-2).

Then the least number of cosets supporting a joint pair is **A+1**.
Every set of A+1 distinct cosets works. Every smaller set fails the
inverse equations alone.

Here is the exact reduction. For $1\le m\le2^h$, the integer mL
has binary weight h. Consequently $J_0=\{0\}$ in the stated degree
range, and the flag may be supported on a single chosen coset. At
m=0,1 the integer $1+mL$ has weight one. At $2\le m\le2^h$,

    wt_2(1+mL) = h+1 - ν_2(m-1).

This follows by writing
$1+mL=(m-1)2^h+(2^h-m+1)$ and subtracting the two adjacent binary
weights. If $c=D-h$, the allowed inverse indices are

    J1 = {0} ∪ {1+t·2^(c+2) : 0 <= t < A}.

Multiplication by A modulo Q maps this set onto $0,1,\ldots,A$,
since $A2^{c+2}=2^h=-1\bmod Q$. Set $y_i^A=z_i$, using the unique
A-th root in this odd-order group. The inverse equations become the
ordinary Vandermonde conditions
$\sum_i c_i y_i^j=1_{j=0}$ for $0\le j\le A$.

With at most A nodes, their vanishing polynomial has degree at most A.
Applying the proposed moments to it would give both zero (evaluation
on its roots) and its nonzero value at zero. With A+1 nodes, interpolation
supplies the unique solution

    c_i = product_(j≠i) y_j/(y_i+y_j).

All coefficients are nonzero. Thus every point of the chosen union is
an inverse miss, and a flag supported on its first coset introduces no
additional joint misses. This construction pins both values at zero.
The exact nonzero miss fraction is

    (2^(2h-D-2)+1)/(2^h+1).

In particular at D=h it approaches one quarter. To make this fraction
at most $2^{-s}$ for $1\ll s\ll h$, the degree must grow as
$h+s+O(1)$ within this family. The inverse conditions here impose that
tradeoff even though the flag is already possible on a single coset.

For $A\ge2$, an erasure support of exactly A+1 cosets meeting the same
degree cap exists if and only if $A+1$ divides $2^h+1$. The qualifying
supports are precisely cosets of the order-(A+1) subgroup in the quotient
group; arbitrary supports need the weighted corrections above.
To prove necessity, such an
erasure would have $c_i=1$ and zero power sums of the y's at every
index 1 through A. Let t=A+1 and write the vanishing polynomial in
elementary symmetric coefficients $e_j$. Newton identities give
$e_j=0$ for odd $1\le j<t$. Every y lies on the norm-one group, so
$y^{2^h}=1/y$ and
$e_{t-j}=e_t(e_j)^{2^h}$. Since t is odd, these equations also kill
all even intermediate coefficients. The polynomial is $Y^t+e_t$,
so its t distinct roots form a coset of the t-th roots of unity.
They can lie in the Q-element group exactly when t divides Q.
Conversely that subgroup coset makes all required power sums vanish.
For A=1 the unrestricted minimum is two cosets; an erasure flag
cannot have that even support because its zero moment is one.

The cases A=2 and A=4 give the requested three- and five-coset families.
Three erasure cosets meet the optimum exactly when h is odd. Five
do so exactly when $h=2\bmod4$. These statements hold for the entire
specified families, independently of the finite experiments.

## Exact bounded optima and a global strict comparison

The checker enumerates every support containing the first coset,
through size five, for the cases in this table. Common scaling ensures
that every arbitrary support has such a representative. The all-size
erasure minimum is computed by enumerating the entire binary space of
H-invariant admissible success masks using the 056 cyclotomic criterion.

| k | D | L | Q | Least joint cosets | Joint misses attained | Least erasure cosets | Erasure misses |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 3 | 9 | 7 | 3 | 27 | 3 | 27 |
| 8 | 4 | 17 | 15 | 5 | 85 | 5 | 85 |
| 8 | 4 | 15 | 17 | 5 | 75 | 17 | 255 |
| 8 | 5 | 15 | 17 | 3 | 45 | 5 | 75 |
| 10 | 6 | 31 | 33 | 5 | 155 | 11 | 341 |
| 12 | 7 | 117 | 35 | 5 | 585 | 7 | 819 |

For the erasure enumeration, H-invariance of $g=xU$ permits only
positive exponents divisible by L. Those which also satisfy the
zero-at-zero inverse degree cap are exactly the admitted orbits of 056
with leaders divisible by L. The binary dimensions in the listed
cases are 3, 6, 0, 8, 12, 7 respectively. Enumerating their sum spaces
finds the true maximum success support over *all* numbers of cosets;
it also supplies a witness. Both U and its consistent flag are then
checked by their full additive-cube Möbius transforms.
[056 degree characterization and field implementation](../056-reciprocal-density/finite.md)

At **k=8, D=4**, the five-coset pair with L=15 has **75 actual nonzero
misses**. The global minimum for a consistent erasure pair at this cap,
allowing any failure set, is **85** by the 056 exhaustive orbit census.
The new checker repeats that census and constructs both new words on
all 256 inputs. Thus the advantage here already appears at half the
input dimension. It is independent of the L=15 erasure restriction.
Using the binary polynomial basis modulo
$X^8+X^4+X^3+X+1$, multiplicative generator 3, take coset indices
$0,1,2,3,4$. The inverse correction coefficients and flag bits are

    c = (238, 142, 237, 62, 178),      b = (1, 0, 0, 0, 0).

The supplied inverse on coset i is $(1+c_i)/x$. Both words have degree
four, both are correct at zero, and every chosen coset has all fifteen
points wrong. The global unrestricted optimum at this cap is not
determined by the coset calculation.

## The flag eliminates inverse-feasible supports

For **k=12, D=7, L=117**, all 52,956 supports containing the first coset
and having at most five members were examined. No set of four or fewer
supports the inverse. Among the 46,376 five-coset supports, 75 support
an inverse, of which only **15** also admit a degree-seven Boolean flag.
The exact constrained joint optimum is therefore five cosets (585
sites). All-size erasure enumeration gives seven (819 sites).

In the basis modulo $X^{12}+X^3+1$, with generator 3, the jointly
successful indices and corrections are

    indices = (0, 5, 10, 15, 20),
    c = (3361, 1186, 1, 1186, 3361),
    b = (1, 1, 0, 1, 0).

The full words both have degree seven, verified on all 4096 inputs.
For comparison, indices $(0,1,10,15,21)$ permit a degree-seven
inverse with its errors confined to the union, but cannot support a
degree-seven flag with the required agreement outside it. The saved
data contain the inverse correction coefficients and its directly
computed degree. This is a feasibility difference at the same
candidate support, rather than a comparison of bit errors.

The data additionally check 920 small-support cases against the full
additive-coordinate syndrome-span criterion, independently of the
reduced multiplicative moments. The unit-circle row formulas are
verified for h=2 through 10, and named Vandermonde constructions
are replayed on full fields through 4096 inputs. The archived
[parameters and results](unions-results.json) state the complete
normalized support counts, coefficient vectors, field encodings and
both output degrees. General formulas above have written proofs.
The finite censuses do not extrapolate to an optimum for arbitrary
supports in growing dimensions.
