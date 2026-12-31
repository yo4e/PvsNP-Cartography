# What the binary elimination checks

[geometry.py](geometry.py) uses bit vectors indexed by all 512
positions, with XOR elimination over GF(2). See [output](geometry.txt).

* **Graph.** For p=t+q and q the sum of three or four disjoint
  pairs, restrict all 130 binary monomials of degree ≤3 to p=0.
  The kernel dimension is ten. Multiplication of the ten affine
  basis functions by p gives ten independent words of degree ≤3.
  Thus for the rank-eight graph the stated division is also
  checked on the entire scalar cubic space in normal coordinates.
* **Collinearity.** For W=b(Vx+v), leave all 512 values of b
  unconstrained. After input and output coordinate changes, the
  components of Vx+v are r coordinate bits, with a constant 1
  appended if v is outside the image. Other components vanish.
  For each displayed component z, test the degree of bz by its
  sums against all monomials of degree ≤6. These must vanish
  for a quadratic on nine bits. Conversely a top monomial of
  degree ≥3 can be isolated by its complementary monomial, so
  the tests suffice. The kernel has dimension ten plus the number
  of invisible points, where Vx+v vanishes. The ten affine selectors
  are independent on the visible set. This verifies the exact
  implication for ranks eight and nine, for either offset type.
  At rank eight with v in the image, demanding that the particular
  selector b be affine everywhere would incorrectly discard two
  degrees of freedom.
* **Negative cases.** The final two tests evaluate concrete words
  from the [failed shortcuts](../../graveyard/069-ten-space.md).
  The two balanced-quarter examples have polar lists
  (0,A,A,0) and (0,A,B,A+B), with A and B disjoint binary pair
  products. A free linear bit balances the final quarter. Direct
  multilinear transforms check the cubic degree.

The eliminations do not test the whole field-valued input space.
They target exact implications used after the geometric reduction.
