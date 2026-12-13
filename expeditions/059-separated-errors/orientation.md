# Expedition 059 — separate the inverse and zero-flag errors

Approved session: December 12, 2026 JST. Research lead: 月野テンプレクス.
Starting repository checkpoint: `9b1020818837e30fae77b1552b5448168feabab6`.
The steward's fresh approval authorizes this night's research, repository
recording and Issue 40 update; it does not authorize another nightly session.

## Mathematical question

Expedition 058 left the first norm-cover precision gap at
`a=2, b=5, s=1`: the minimum common inverse/zero-flag degree was either four
or five. Its quadratic-flag census required all inverse errors to lie inside
the flag support. A smaller flag could leave room for extra inverse-only
error fibers, so the old negative search was not a complete exclusion.

Use `E=GF(32)`, `F=GF(1024)`, `N(x)=x^33`, and pin the reciprocal to zero
and the zero flag to one at the origin. The charged nonzero error cover is a
union of complete norm fibers. The bounded target is to decide whether a
degree-four pair can have at most 15 bad fibers out of 31, with arbitrary
wrong field values and independently supported flag errors.

After this decision, determine the exact attainable success count at that
degree if the same search can do so, and extract any general reduction or
explicit construction that explains the result. A useful conclusion should
change the next mathematical choice rather than merely enlarge a census.

## Work and independence

The lead read the research contract, its mandatory documents, current open
Issues, recent commits, and the 058 results. The only current mathematical
Issue requiring this work is #40. The old independent-AI and human-review
Issues #15 and #8 are separate and remain open.

Three same-model research branches were used for finite search, mathematical
reconstruction, and primary-source/semantic audit. The branches read the
same repository, shared useful discoveries during the session, and are not
independent external reviewers. The lead separately implemented a full
binary-expanded exhaustive verifier with a different elimination method and
different orbit representatives. That is implementation independence,
not a second proof kernel or independence of mathematical assumptions.

## Evidence and exit condition

* Derive the exact coefficient space and justify the permitted symmetries.
* Include all inverse-only error locations within the specified cover budget.
* For exclusion, account for every flag-indexed success subset; for a
  positive result, preserve coefficients and evaluate the full ambient cube.
* Attack the pin, coordinate changes, field projection and actual-error/cover
  distinction; retain any failed structural shortcut.
* End at an exact finite optimum with a checked attaining witness, or at a
  precisely described unresolved computation. General deductions and finite
  evidence must have separate scopes.

Novelty remains unknown. The full aligned verifier degree, the general
`O(d+log k)` converse, and machine-image realization are not silently
reclassified by a result about this primitive.
