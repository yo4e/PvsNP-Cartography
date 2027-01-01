# A simultaneous restriction of five components

Use the [setup](orientation.md) at s=2, a≥4. The quartic on the
full seed field has support fraction ≤1/4 and satisfies T(4).
Thus [069's separate rank estimate](../069-ten-space/extension.md)
applies at b=2a+5≥13. In particular the fourth derivative has
binary output rank ≥5. We rely on that internal argument, including
its separate b=15 case, and on the strict binary weight classification.
For h=b−1, factoring the outside bit transfers that rank to the
cubic on H. For h=b, use the quartic as is.

## One cut

Let W be an affine binary n-space with direction V. Choose five
binary functionals on the output so that their degree-t parts are
independent. Top parts are elements of the exterior power of V*
by the square-free binary degree filtration. For a nonzero top
form P the restriction to either side of the cut with normal ℓ≠0
loses that top exactly when

    ℓ ∧ P = 0.

In a basis beginning with ℓ this says every active top monomial
contains the first factor. Setting the corresponding variable to
either constant then kills its degree-t part. The kernel in ℓ
is linear and has dimension ≤t, since in a basis starting with
independent kernel members every term must contain them all.
See the [source comparison](source-audit.md) for the scalar version.

Apply this bound to **every nonzero combination** of the five
chosen tops. If

    2^n−1 > 31(2^t−1),

one nonzero normal avoids all their kernels. On either side of
this cut the five restricted tops remain independent. Choose the
side with smaller support size, breaking ties arbitrarily. Density
does not increase. Each step uses the current space, so no union
bound over the number of steps is needed. Alternatively fix the
entire chain of directions before selecting the lightest parallel
translate at the end. Translation affects only lower terms.

## Stop at the two previously analyzed sizes

| r | t | starting dimension | stop | last cut has normals | bad normals at most | final support at most |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 2a+4 | 10 | 2047 | 217 | 512 |
| 2 | 4 | 2a+5 | 11 | 4095 | 465 | 512 |

Restrictions preserve T(t). On the last flat the span of values
has dimension at least five because its top already does. The
[two small-space implications](transfer.md) now supply an empty
five-flat at r=1 or six-flat at r=2. In either case this is an
actual empty flat in H. **Take a largest one in H afresh.**
We neither pull back an empty flat through a projection nor
impose the weighted cap or a pin on the last restriction.

In particular the argument answers the first question of 069
in a slightly different way. In the twelve-space we only need to
force dimension five. At d=5 the [slope argument](hyperplane.md)
excludes maximality as well as all larger d. A naked lower bound
of six from the restriction step is unnecessary.
