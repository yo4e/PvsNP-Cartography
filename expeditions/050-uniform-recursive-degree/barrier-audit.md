# Barrier and scope audit

## What has been proved in writing

One explicit public variant of the BV/source038 recursive verifier admits
an exact honest-row degree bridge, and its arbitrary-word soundness gives
a necessary bound from low actual failure to assignment approximation.
These are implementation and algebraic consequences under stated source
hypotheses. They are not an unconditional lower bound against a general
circuit class, let alone a P-versus-NP separation.

## Relativization

No argument here separates complexity classes relative to an oracle.
The proofs manipulate finite-field codes, fixed query maps, Boolean gates,
and an existing structured CSP reduction. An eventual hierarchy application
would need its precise algorithm, time bounds and witness quantifiers;
none is supplied by choosing better auxiliary bases. There is no claimed
escape from the Baker--Gill--Solovay barrier.

## Natural Proofs

The degree bounds describe witnesses of one public verifier. The minimum
over all satisfying assignments is explicit. No large, efficiently
recognizable property distinguishing arbitrary hard truth tables from
small circuits has been constructed. In particular, one high-degree
honest codeword or compiler gate does not prove all satisfying witnesses
are hard. Any future approximation obstruction must address that minimum
and the relevant constructive/largeness conditions, rather than claim the
Natural Proofs barrier has disappeared.

## Algebrization

Finite-field interpolation, linearized polynomials and low-degree testing
are the central tools here. Nothing in the new envelope or leaf circuit
has been shown to fail an algebrizing simulation. No such escape is needed
for the scoped degree bridge. An eventual broad separation would require
a new, specifically identified step and an independent barrier analysis.

## Existing exact interfaces and novelty

BV14 Theorem 2.2 already gives fixed XOR variable reads after enumerating
polynomially many beta values. Its Theorem 1.5 proof uses that structure.
Exact degree-r assignment verification already reduces directly to
degree-at-most-3r clause polynomials with an appropriate counting ledger.
The full recursive bridge is therefore not advertised as a new exact-
assignment hierarchy lower bound. Targeted primary reading established
the source conditions, not global literature novelty. Status remains
`novelty-unknown`.

## Evidence separation

The all-depth claim has a joint-polynomial induction and explicit affine
token/envelope proofs. The finite actual-field controls check specific
implementations, including mixed paths and a larger ambient tower. Only
the stated small seed cubes are exhaustive. There is no new Lean run, CI
result, independent external review, or numerical optimal soundness claim.
All gate and pin clauses count; the new clause count M cannot be copied
from an earlier circuit. The robust parameter is V/N, not V/(MN).
