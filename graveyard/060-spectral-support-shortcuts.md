# Spectral-support shortcuts that do not survive their hypotheses

Expedition 060. Status: refuted shortcuts; the corrected statements retain
their explicit hypotheses. No unrestricted reciprocal optimum is inferred.

## 1. Padding an incidence diagram preserves inverse degree

**Attraction.** The 059 three-flat diagram still has support density `9/16`
when extra input coordinates are unused. Its three output amplitudes still
span three binary dimensions.

**Failure.** Boolean seed degree and support density do not determine the
weighted univariate spectrum. The field and the division after norm
composition matter. With the same coordinate masks and field labels
`[1,3,9]`, the actual ambient inverse degree is four at `b=5` but seven at
`b=6`, while seed degree stays two and the support density stays `9/16`.
These full-field controls have respectively 561 and 2275 failed nonzero
addresses. The general flat-component bound already forces degree at least
`b-1` at `a=2` for any three-dimensional output span with such a codimension-two
component.

**Salvage.** Preserve the incidence description as a support calculation.
Analyze the canonical spectrum separately. Retuning weights on a fixed
coordinate fixture is a bounded construction search, not a search over all
embeddings or all seeds.

## 2. A decomposition into flats automatically supplies a flat scalar component

**Attraction.** For independent amplitudes a binary linear functional can
isolate each flat. It is tempting to apply the same conclusion when the
amplitudes are dependent.

**Counterexample.** In three seed bits, set

    A0=(1+x1)(1+x2),   A1=(1+x1)x2,
    R=A0+A1=1+x1,      G=1+R=x1.

Each displayed flat has codimension two, but equal amplitudes merge them
into a hyperplane. At `a=3,b=3`, the actual inverse degree is four. The
unqualified two-flat formula `(a-1)*2+b-2` would give five. The pin
`G(0)=0` is satisfied and G is nonzero. Its output span has dimension one.

**Salvage.** Assume an actual flat scalar component, or sufficient amplitude
independence. Do not replace a component condition by the appearance of an
arbitrary overlapping decomposition. The quadratic-product bound is a
different statement and needs a nonzero quadratic part; this example's
quadratic part cancels completely.

## 3. A quadratic expression necessarily has a nonzero quadratic part

**Counterexample.** Repeating a binary product twice with the same weight
cancels it in characteristic two. An arbitrary affine remainder can be
`G(Y)=Y`, whose inverse degree is only `a-1`. Even a single repeated factor
obeys `ell(Y)^2=ell(Y)` for a binary form. Neither is a nonzero quadratic.

**Lesson.** Count the represented function's actual quadratic part, after
cancellation, before applying the Moore-row obstruction.

## 4. One field multiplication counts as one binary product

**Counterexample.** `G(Y)=Y^3=Y*Y^2` has inverse degree `2a-1`. At `a=2,b=5`
the full ambient lift has degree three, below the purported one-product
bound six. Its two displayed factors are field-valued, not binary-valued
affine forms. Expanding one field multiplication into binary products has
a different cost.

**Lesson.** The representation theorem is not an unrestricted arithmetic-
circuit or Boolean-circuit lower bound. The codomain of each factor is a
material part of the model.

## Reproduction

[Actual-field checker](../expeditions/060-spectral-support/verify_lifts.py)
replays the padding, merged-flat and field-valued-factor examples directly
on ambient truth tables. The main experiment includes dependent-factor and
quadratic-cancellation controls. The known norm-trace quadratic family in
the expedition also shows why the prescribed-flat degree is not a universal
Boolean-erasure optimum.
