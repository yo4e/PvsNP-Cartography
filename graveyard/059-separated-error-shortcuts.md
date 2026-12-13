# Separate errors do not rescue the first degree-four precision tier

Approved December 12, 2026 JST session; [Expedition 059](../expeditions/059-separated-errors/conclusion.md).

## 1. Half-error precision at the first unresolved norm tier

**Candidate.** At `a=2,b=5,D=4`, a small quadratic zero flag might leave
enough of the 15-fiber error budget for additional inverse-only errors to
achieve nonzero-input error at most one half.

**Why it was attractive.** Expedition 058 excluded only covers equal to the
flag support. Flags of weights eight and twelve leave genuine unused room.
Its two-product obstruction also did not classify all vectorial quadratics.

**Failure point.** The complete flag-plus-extra-errors search rejects every
candidate at 15 successes, an even stronger target than the required 16.
An independently implemented binary-expanded exhaustive replay agrees.
The exact optimum is 14 successes and 17 failures among 31 nonzero fibers.

**Salvage.** A three-product weighted residual attains that optimum with a
smaller flag support. It improves the degree-four Boolean-erasure baseline,
but its error exceeds one half. No failure claim is made for higher degree,
larger seed dimension or arbitrary non-norm actual-error models.

## 2. A universal same-degree flag is false

**Temptation.** Projecting `1+G` to a bit might always supply the zero flag
at the inverse's degree.

**Counterexample.** The exact reciprocal on `GF(2^(ab))`, pinned to zero,
has Boolean degree `ab-1`; its exact zero indicator has degree `ab`.

**Repair.** The projection gives degree at most `a floor((D+1)/a)`.
The same cap is sufficient when `D` is not `a-1 mod a`. At the exceptional
caps an extra degree can be necessary. Projection is before division;
058's binary-projection warning for the reciprocal itself is unchanged.

## 3. A low-support quadratic classification fails

**Candidate.** A vectorial quadratic residual on five bits with support at
most sixteen and no full-support scalar component might be forced into a
common-linear-factor family or output rank at most two.

**Counterexample.** On `GF(2)^5`, take

    R(x)=(x1*x2, x3*x4, x1*x3).

Its support has sixteen points and spans the full input space; its output
span has dimension three. Among its seven nonzero scalar components, five
have weight eight and two have weight twelve. None has weight sixteen.
Translate a support point to the origin and apply an invertible output
coordinate map to make its nonzero value the distinguished value one if a
pinned residual is desired. These operations preserve the stated support
and output-rank properties. The two disjoint quadratic products also rule
out a common affine-linear support factor.

**Lesson.** The component-weight identity does sharply constrain the
possibilities, but it does not supply that classification. A false shortcut
must not replace the exhaustive exclusion. The counterexample is not
claimed to satisfy the special weighted inverse exponent restriction.
The distinction between low-support geometry and weighted spectrum remains
a useful next question. [Exact construction and controls](../expeditions/059-separated-errors/theory-geometry.md)
