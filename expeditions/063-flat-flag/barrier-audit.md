# Barrier and adversarial review

The exact target is a minimum in a prescribed norm model. It makes no
unrestricted time or circuit claim. See [the barrier map](../../map/BARRIERS.md).

* **Relativization.** The proof works on explicit finite fields even
  in the presence of an unused oracle. It supplies no simulation of
  arbitrary oracle machines and no class equality or separation that
  would have to hold in the two Baker–Gill–Solovay worlds.
* **Natural Proofs.** Checking a supplied table and the required
  moments takes polynomial time in its truth-table length. For a=2,
  b=s+5 the allowed Boolean support count is bounded above by
  Σ_{j≤32} binom(2^b,j), a vanishing fraction exponentially small
  in table length. There is no property shown useful against general
  circuits. No conclusion about the conditional barrier follows.
* **Algebrization.** The extension argument uses an actual subfield
  and exponent folding modulo its group order. It provides no
  asymmetric oracle statement for arbitrary algebraic extensions
  in the sense of Aaronson and Wigderson.

## Attempts to falsify the result

1. **Use the wrong denominator.** The smaller table charges 30
   nonzero fibers. With 129 inputs each that is 3,870, not 30/128
   of the ambient cube. The 387 flag-only errors are charged even
   though the quotient is correct there. Independent multiplication
   checks distinguish both pins. The bound assumes whole fibers.
2. **Drop a constraint.** The sparse test compares the complementary
   moment list with every original weighted exponent inequality.
   Equal changes to two values leave the first parity test intact
   and break the next one. The direct fourteen-bit subset transform
   avoids the moment formula entirely.
3. **Misuse periodicity.** Periodicity of the preliminary block word
   is compatible with size 36. Once its support contracts, periodicity
   is lost. The free term can change support even though it cannot
   repair a forbidden coefficient. The [post-mortem](../../graveyard/063-flat-flag.md)
   gives an explicit failed inference.
4. **Fold only the weight.** A carry may shorten the low run of ones.
   The transport argument bounds the lost run by the *number* of
   carries. Positive exponents cannot fold to the all-ones mask since
   each tested index has weight strictly below the old field dimension.
   Zero is treated separately. Replacing the residual by the original
   seed when extending by zero would corrupt every new point.
5. **Treat a choice as a theorem.** The flag proof excludes the other
   weights only at b=7, after averaging. It places no shape requirement
   on the original nonsymmetric word. The search does not enumerate all
   four-spaces, all ranks, all errors or all b. An odd b with no selected
   base divisor has no certified answer from subfield transport.
6. **Confuse review modes.** Same-model branches supplied competing
   constructions, exclusions and cross-checks, sharing the repository
   setup and exchanging lemmas. They are internal checks. The finite
   outputs, analytic transport and earlier lower bound play distinct
   roles. No Lean execution, external acceptance or novelty promotion.
