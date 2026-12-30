# 068 — Four missed shifts need not be independent

**Proposed shortcut.** Four missed edges at a quartic coefficient
and four independent output basis elements should give four
independent Frobenius rows. If so every adjacent quartic coefficient
would disappear at once.

**Attraction.** Four consecutive shifts work by root counting.
The same is true along any four-term arithmetic progression with
nonzero step modulo eleven.

**Failure and counterexample.** Work in the polynomial basis with
modulus X¹¹+X²+1. The independent elements 1,2,104,948 give
the following rows at shifts 0,1,2,8, using decimal field encodings.

    1    2   104   948
    1    4  1098  1816
    1   16   587   357
    1  380  1555   199

Their rank is three. Translating the shifts by seven gives the
missed set for masks 75 and 77. Both [elimination](../expeditions/068-projections/spaces.cpp)
and [projective slopes](../expeditions/068-projections/independent.py)
retain that space. The matrix concerns the coefficient test. It
does not construct a capped word of small support.

**Lesson and repair.** Arbitrary Frobenius exponents need a different
argument. The [joint census](../expeditions/068-projections/census.md)
retains seven patterns. Checking the union of masks across incompatible
patterns would lose the obstruction: for instance 83 and 201 together
pass the support-only symmetry test. The
[cubic difference argument](../expeditions/068-projections/quartic.md)
uses the actual patterns, including the exceptional row requiring
an additional trace calculation.
