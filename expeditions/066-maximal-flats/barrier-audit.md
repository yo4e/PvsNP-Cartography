# Scope and barriers

The quantity here is the degree of an approximant to a fixed
component of a verifier. Complete norm fibers pay for all
nonzero errors. Taking a projection and using symmetry depends
on that precise accounting. Allowing scattered errors, optimizing
the whole verifier or restricting to the actual machine image
requires new arguments. See the [model](orientation.md) and
the repository [barrier map](../../map/BARRIERS.md).

* **Relativization.** The moment and dimension inequalities stay
  valid for the stated finite objects in the presence of an
  arbitrary oracle. They offer no way to turn a computation with
  oracle gates into such a word with controlled binary degree or
  the stipulated error cover. There is no oracle class separation
  to compare to Baker–Gill–Solovay.
* **Natural proofs.** Given a truth table, one can check degree,
  moments and support by elementary transforms. The exclusion
  concerns a particular pinned inverse target and a restricted
  family of approximants. There is no density calculation for
  a property useful against general small circuits. High degree
  alone permits tiny circuits, for example a product of input
  bits. No inference about the Razborov–Rudich barrier follows.
* **Algebrization.** The argument uses multiplication by the
  actual field coordinate and the fact that carrying changes
  the binary exponent. Even access to an algebraic extension
  of an oracle would not supply a bound on the degrees of
  compositions of arbitrary oracle gates of the required form.
  No algebrizing separation or escape step is proposed.

The concrete change for Issue 40 is the removal of the flag
assumption at the first split and a matching construction beyond
it. Bridging component error to verifier failure remains open.
