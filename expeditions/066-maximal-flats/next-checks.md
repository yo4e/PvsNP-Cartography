# Checks on the next split

Run [next.py](next.py) with Python 3.12 and the standard library.
Compare its stdout with [next.json](next.json). The runs are
deterministic, including the choices of field, stage multipliers
and hyperplane. No network or external data is used.

    python3 -B next.py > /tmp/next-split.json
    cmp next.json /tmp/next-split.json

Take m=2a+2, t=a+2 and b=s+m. Field elements use polynomial bits
with the constant low. The first monic modulus with a full cycle
of X on all nonzero residues sets the arithmetic. At s=1 use
the trace formula on E. At s=2 the last paired term gives the
zero map on E, with the displayed Q construction still used.
At higher s, take the first admissible nonzero c at each stage.
Compute the paired coefficients directly and check the resulting
map on each basis vector against composition by D and its adjoint.
Test the kernel size after every step, then evaluate Q on every
element of the final kernel K, checking that all values are binary.

For odd b the output includes a shift in K taking the zero set
of Q to its complement. For even b the program counts intersections
of that zero set with all linear hyperplanes of K via binary
character sums. Every linear form on K has the same number of
ambient lifts, removed in the reported histogram. Use the first
coordinate hyperplane meeting the budget and verify its size.
The following are the resulting support sizes including zero.

| a | s=1 | s=2 | s=3 | s=4 | s=5 | Budget |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 256 | 256 | 256 | 240 | 256 | 256 |
| 4 | 1024 | 992 | 1024 | 992 | 1024 | 1024 |

Recover positive canonical coefficients of R from its actual
support by [complementary moments](../063-flat-flag/transport.md).
For exponent 2^b−1 the sum includes the constant contribution
from zero. Since R is Boolean, squaring carries a coefficient to
the coefficient at the cyclically doubled exponent. One moment
therefore checks activity for a full orbit, and the weighted cost
is evaluated on **all** active exponents. An independent binary
multilinear transform checks the seed degree. All ten samples have
degree s+1 and inverse cost a(s+2). These tests give individual
witnesses. They do not determine an unrestricted lower bound or
supply a general existence proof.
