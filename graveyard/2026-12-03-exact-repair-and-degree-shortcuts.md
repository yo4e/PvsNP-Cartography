# Exact-repair, averaging, and small-case degree shortcuts

December 3, 2026 JST. These failed routes are preserved from Expedition 052.

## 1. Repair a very close low-degree source guess exactly

**Attraction:** find a satisfying degree-O(d+log k) source function, then use
the known exact compiler. **Failure:** the affine chain f_0=1,
derivative_i f_i=f_(i-1) forces every exact witness to have degree at least
m. A named degree-(t+b) guess nevertheless has distance
(2^-t-2^-m)/J to SAT. Choosing t=floor(sqrt(m)) makes the error
superpolynomially small while any constant-factor exact degree repair fails.
**Salvage:** a robust lift may have genuinely positive failure and must, in
its below-gap low-degree range, supply a non-codeword A. This counterexample
does not disprove that lift. See constructive.md and degree-cost.md.

## 2. Average a translation orbit without the required closure

**Attraction:** source constraints are invariant under simultaneous alpha
translation, so an orbit average seems to remove alpha dependence.
**Failure:** over GF(2), an even orbit XOR sends a required constant-one row
to zero. For the affine/majority-closed opposite-bit relation with orbit
01,10, meet and join are 00,11, both invalid. A fractional real average
is not a Boolean assignment, and tie breaking need not preserve a model.
**Correction:** that opposite-bit example only refutes an invariant orbit
solution; with b=1 its degree-one witness does not refute a degree-b bound.
The stronger overstatement was removed.
**Salvage:** AND/OR closure really does support the orbit meet/join proof;
Horn and dual-Horn sources have an exact type quotient.

## 3. Treat every tiny named pair distance as Delta_d

**Attraction:** the named pair has distance 2^-3r/J in every finite fixture.
**Concrete failure:** r=1,m=3,J=32 uses four active variable types, with
rows alpha_0,alpha_1,alpha_2 and alpha_0+alpha_0 alpha_1 alpha_2.
Repeat these four rows periodically across all beta types using only their
low two bits. The free padding permits this exact satisfying completion,
whose full degree is five. The named approximant has degree six. Therefore
Delta_6=0, although the zero-padded named pair differs on 1/256 of the domain.
**Repair:** check_global_anf.py now distinguishes named_pair_distance from
a theorem-based Delta value, emits null outside r+b<=d<3r, and explicitly
checks the periodic completion. The general main proof already states the
nonempty interval; no interval-free promotion is retained.

## 4. Introduce an unnoticed degree-2r intermediate

**Attraction:** rewrite y=a(1+bc) using a separate source row for bc.
**Failure:** that row is part of the assignment metric. Retaining it adds
a degree-2r row; replacing it by zero adds an error of density 2^-2r/J,
larger than the intended 2^-3r/J. Thus the named degree-r rowwise
approximation and its error no longer describe the same source.
**Salvage:** the four direct width-three graph clauses require no bc row.
This is a statement about the source graph, not permission to omit actual
auxiliary rows of the fixed full verifier.

## 5. Use the previous rigidity floor to refute every O(d+log k) converse

**Attraction:** high exact source degree and tiny source error might seem
enough. **Failure:** throughout its relevant range, the entire displayed
051 floor is at most 2^-D. The positive-source-error threshold is
2^-u(d)/(3J). Once D>=u(d)+ceil(log2(3J)), the floor is at most that
threshold and cannot alone contradict a polynomial-loss upper bound.
The hidden constant in O(d+log k) matters.
**Salvage:** the new family gives a necessary leading factor three, with
the genuine all-witness/all-proof quantifiers. It does not exclude factor
three or larger, nor prove that factor three can be attained.

All references above are in
[Expedition 052](../expeditions/052-noncanonical-repair/conclusion.md).
No failed approximation algorithm here is promoted into a lower bound on
all allowed shared proof tuples without the separate rigidity argument.
