#!/usr/bin/env python3
"""Public shape envelopes for recursive affine Reed--Solomon geometry.

This standalone module implements the explicit geometric variant described in
recursive-geometry.md. Finite executions are implementation controls, not a
proof for arbitrary parameters. The k=6,a=1 case is algebra-only and makes no
claim about the source verifier's positive soundness gap.
"""

from dataclasses import dataclass


def require(test, message):
    if not test:
        raise RuntimeError(message)


def xor(values):
    answer = 0
    for value in values:
        answer ^= value
    return answer


def dot(basis, index):
    return xor(value for i, value in enumerate(basis) if index >> i & 1)


def binary_remainder(a, b):
    require(b != 0, "zero binary divisor")
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def binary_gcd(a, b):
    while b:
        a, b = b, binary_remainder(a, b)
    return a


def binary_square_mod(a, modulus):
    square = sum(1 << (2*i) for i in range(a.bit_length()) if a >> i & 1)
    return binary_remainder(square, modulus)


def prime_divisors(n):
    answer = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            answer.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        answer.append(n)
    return answer


def irreducible(modulus, degree):
    if modulus.bit_length() != degree+1 or not modulus & 1:
        return False
    targets = {degree//p for p in prime_divisors(degree)}
    root = binary_remainder(2, modulus)
    x = root
    for j in range(1, degree+1):
        x = binary_square_mod(x, modulus)
        if j in targets and binary_gcd(x ^ root, modulus) != 1:
            return False
    return x == root


def finite_base_modulus(k):
    """A bounded fixture search, not the general polynomial-time construction."""
    if k == 8:
        return 0x11B  # Exact compatibility with Expedition041.
    for modulus in range((1 << k) | 1, 1 << (k+1), 2):
        if irreducible(modulus, k):
            return modulus
    raise RuntimeError("no irreducible fixture modulus")


class FieldOperations:
    def power(self, x, exponent):
        require(exponent >= 0, "negative exponent")
        value = 1
        while exponent:
            if exponent & 1:
                value = self.mul(value, x)
            exponent >>= 1
            x = self.square(x)
        return value

    def inv(self, x):
        require(x != 0, "zero inverse")
        return self.power(x, (1 << self.bits)-2)

    def trace(self, x):
        answer = 0
        for _ in range(self.bits):
            answer ^= x
            x = self.square(x)
        require(answer in (0, 1), "absolute trace not binary")
        return answer


class BinaryField(FieldOperations):
    def __init__(self, bits, modulus=None):
        self.bits = bits
        self.modulus = finite_base_modulus(bits) if modulus is None else modulus
        require(irreducible(self.modulus, bits), "reducible base-field fixture")
        self.bound = 1 << bits
        self.mask = self.bound-1
        self.square_columns = tuple(binary_square_mod(1 << i, self.modulus)
                                    for i in range(bits))

    def mul(self, x, y):
        answer = 0
        while y:
            if y & 1:
                answer ^= x
            y >>= 1
            x <<= 1
            if x & self.bound:
                x ^= self.modulus
        return answer

    def square(self, x):
        return dot(self.square_columns, x)


class QuadraticField(FieldOperations):
    def __init__(self, base):
        self.base = base
        self.bits = 2*base.bits
        self.mask = (1 << base.bits)-1
        self.trace_one = next(1 << i for i in range(base.bits)
                              if base.trace(1 << i) == 1)
        require(base.trace(self.trace_one) == 1, "quadratic is not certified irreducible")

    def mul(self, x, y):
        a, b = x & self.mask, x >> self.base.bits
        c, d = y & self.mask, y >> self.base.bits
        ac = self.base.mul(a, c)
        bd = self.base.mul(b, d)
        low = ac ^ self.base.mul(self.trace_one, bd)
        high = self.base.mul(a ^ b, c ^ d) ^ ac
        return low | (high << self.base.bits)

    def square(self, x):
        a, b = x & self.mask, x >> self.base.bits
        bsquare = self.base.square(b)
        low = self.base.square(a) ^ self.base.mul(self.trace_one, bsquare)
        return low | (bsquare << self.base.bits)


def independent_basis(vectors):
    pivots = {}
    for vector in vectors:
        while vector:
            pivot = vector.bit_length()-1
            if pivot in pivots:
                vector ^= pivots[pivot]
            else:
                pivots[pivot] = vector
                break
    return tuple(pivots[p] for p in sorted(pivots))


def member(vector, basis):
    for b in reversed(basis):
        if vector >> (b.bit_length()-1) & 1:
            vector ^= b
    return vector == 0


def auxiliary_extension(envelope, count, field_bits):
    basis = independent_basis(envelope)
    answer = []
    for i in range(field_bits):
        vector = 1 << i
        if not member(vector, basis):
            answer.append(vector)
            basis = independent_basis((*basis, vector))
            if len(answer) == count:
                return tuple(answer)
    raise RuntimeError("ambient envelope exhausted")


def linearized_value(coefficients, x, field):
    answer = 0
    for coefficient in coefficients:
        if coefficient:
            answer ^= field.mul(coefficient, x)
        x = field.square(x)
    return answer


def subspace_polynomial(basis, field):
    coefficients = [1]  # Z_{0}(X)=X.
    for vector in basis:
        value = linearized_value(coefficients, vector, field)
        require(value != 0, "dependent low basis")
        updated = [field.mul(value, c) for c in coefficients] + [0]
        for j, c in enumerate(coefficients):
            updated[j+1] ^= field.square(c)
        coefficients = updated
    require(coefficients[-1] == 1 and coefficients[0] != 0,
            "vanisher is not monic and separable")
    return tuple(coefficients)


@dataclass(frozen=True)
class ShapePlan:
    shape: str
    d: int
    prefix: tuple
    envelope: tuple
    auxiliary: tuple = ()
    qcoef: tuple = ()
    qcolumns: tuple = ()

    @property
    def low(self):
        return self.d//2

    @property
    def is_leaf(self):
        return not self.qcolumns

    def q(self, x):
        require(not self.is_leaf, "leaf has no recursive vanisher")
        return dot(self.qcolumns, x)

    def qpolynomial(self):
        require(not self.is_leaf, "leaf has no recursive vanisher")
        result = [0] * ((1 << (len(self.qcoef)-1))+1)
        for i, coefficient in enumerate(self.qcoef):
            result[1 << i] = coefficient
        return result


@dataclass(frozen=True)
class NumericState:
    shape: str
    origin: int
    basis: tuple
    live: int
    parameters: tuple = ()


@dataclass(frozen=True)
class AffineState:
    shape: str
    origin: tuple
    basis: tuple
    live: tuple  # (root-bit index or None, XOR constant).
    parameters: tuple = ()


def affine_constant(value, k):
    return (value,) + (0,)*k


def affine_xor(*values):
    require(bool(values), "empty affine XOR")
    return tuple(xor(items) for items in zip(*values))


def affine_evaluate(value, seed):
    return value[0] ^ dot(value[1:], seed)


def affine_is_constant(value):
    return not any(value[1:])


def affine_dot(basis, tokens, offset=0):
    require(len(basis) == len(tokens) and bool(basis), "affine dot dimension")
    answer = [0]*len(basis[0])
    for i, (vector, (index, flip)) in enumerate(zip(basis, tokens)):
        flip ^= offset >> i & 1
        if index is None:
            if flip:
                answer = [a ^ b for a, b in zip(answer, vector)]
        else:
            require(affine_is_constant(vector),
                    "varying coordinate multiplies a varying direction")
            answer[index+1] ^= vector[0]
            if flip:
                answer[0] ^= vector[0]
    return tuple(answer)


class Geometry:
    def __init__(self, k, a, modulus=None):
        require(a >= 1 and k >= a, "invalid root parameters")
        self.k, self.a = k, a
        self.h = (k-2*a).bit_length() if k > 2*a else 0
        # Internal auxiliaries are shape-fixed. Unused source leaf labels can
        # be completed per node; the second bound covers a root that is a leaf.
        self.target_bits = max(k+a+1, k+1+a*self.h)
        self.base = BinaryField(k, modulus)
        self.field = self.base
        self.tower = []
        while self.field.bits < self.target_bits:
            extension = QuadraticField(self.field)
            self.tower.append({"base_bits": self.field.bits,
                               "trace_one": extension.trace_one})
            self.field = extension
        self.theta = 1 << k
        require(self.field.bits > k, "root affine shift needs an extension")
        self.plans = {}
        root_basis = tuple(1 << i for i in range(k))
        root_envelope = independent_basis((*root_basis, self.theta))
        self._build("", k, root_basis[:-1], root_envelope)

    def _build(self, shape, d, prefix, envelope):
        require(len(prefix) == d-1, "wrong public-prefix length")
        require(len(independent_basis(prefix)) == len(prefix), "dependent public prefix")
        require(all(member(x, envelope) for x in prefix), "prefix outside envelope")
        if d <= 2*self.a:
            self.plans[shape] = ShapePlan(shape, d, tuple(prefix), tuple(envelope))
            return
        low = d//2
        auxiliary = auxiliary_extension(envelope, self.a, self.field.bits)
        qcoef = subspace_polynomial(prefix[:low], self.field)
        qcolumns = tuple(linearized_value(qcoef, 1 << i, self.field)
                         for i in range(self.field.bits))
        plan = ShapePlan(shape, d, tuple(prefix), tuple(envelope), auxiliary, qcoef, qcolumns)
        self.plans[shape] = plan
        require(all(plan.q(x) == 0 for x in prefix[:low]), "vanisher kernel mismatch")
        r_envelope = independent_basis((*envelope, *auxiliary))
        require(len(r_envelope) == len(envelope)+self.a, "auxiliaries not globally independent")
        c_envelope = independent_basis(plan.q(x) for x in envelope)
        require(len(c_envelope) == len(envelope)-low, "C envelope lost wrong dimension")
        self._build(shape+"R", low+self.a,
                    (*prefix[:low], *auxiliary[1:]), r_envelope)
        self._build(shape+"C", d-low,
                    tuple(plan.q(x) for x in prefix[low:]), c_envelope)

    def root(self, seed):
        require(0 <= seed < 1 << self.k, "seed outside root cube")
        return NumericState("", self.theta, tuple(1 << i for i in range(self.k)), seed)

    def point(self, state, offset=0):
        require(0 <= offset < 1 << len(state.basis), "offset outside live cube")
        return state.origin ^ dot(state.basis, state.live ^ offset)

    def leaf_auxiliary(self, state):
        """Complete the source's unused leaf labels; these never enter queries."""
        require(self.plans[state.shape].is_leaf, "leaf labels requested at an internal node")
        basis = independent_basis((*state.basis, state.origin))
        require(len(basis) == len(state.basis)+1, "leaf affine basis is invalid")
        return auxiliary_extension(basis, self.a, self.field.bits)

    def descend(self, state, mode, fresh):
        plan = self.plans[state.shape]
        require(not plan.is_leaf, "cannot descend a leaf")
        low, a = plan.low, self.a
        u, v = state.live & ((1 << low)-1), state.live >> low
        if mode == "R":
            require(0 <= fresh < 1 << a, "invalid R fresh chunk")
            beta = state.origin ^ dot(state.basis[low:], v)
            basis = (*state.basis[:low], *plan.auxiliary[1:], plan.auxiliary[0] ^ beta)
            frozen = plan.q(beta)
            child = NumericState(state.shape+mode, beta, basis, u | (fresh << low),
                                 (*state.parameters, frozen))
        elif mode == "C":
            require(0 <= fresh < 1 << (a-1), "invalid C fresh chunk")
            eta = plan.auxiliary[0] ^ dot(state.basis[:low], u) ^ dot(plan.auxiliary[1:], fresh)
            frozen = eta
            child = NumericState(state.shape+mode, plan.q(state.origin),
                                 tuple(plan.q(x) for x in state.basis[low:]), v,
                                 (*state.parameters, frozen))
        else:
            raise RuntimeError("unknown descent letter")
        require(child.basis[:-1] == self.plans[child.shape].prefix, "public prefix mismatch")
        return child, frozen

    def affine_root(self):
        const = lambda x: affine_constant(x, self.k)
        return AffineState("", const(self.theta), tuple(const(1 << i) for i in range(self.k)),
                           tuple((i, 0) for i in range(self.k)))

    def affine_point(self, state, offset=0):
        require(0 <= offset < 1 << len(state.basis), "affine offset outside live cube")
        return affine_xor(state.origin, affine_dot(state.basis, state.live, offset))

    def affine_descend(self, state, mode, fresh):
        plan = self.plans[state.shape]
        require(not plan.is_leaf, "cannot descend an affine leaf")
        low, a = plan.low, self.a
        const = lambda x: affine_constant(x, self.k)
        q = lambda value: tuple(plan.q(x) for x in value)
        u, v = state.live[:low], state.live[low:]
        if mode == "R":
            require(0 <= fresh < 1 << a, "invalid affine R chunk")
            beta = affine_xor(state.origin, affine_dot(state.basis[low:], v))
            basis = (*state.basis[:low], *(const(x) for x in plan.auxiliary[1:]),
                     affine_xor(const(plan.auxiliary[0]), beta))
            frozen = q(beta)
            live = (*u, *((None, fresh >> i & 1) for i in range(a)))
            child = AffineState(state.shape+mode, beta, basis, live,
                                (*state.parameters, frozen))
        elif mode == "C":
            require(0 <= fresh < 1 << (a-1), "invalid affine C chunk")
            eta = affine_xor(const(plan.auxiliary[0] ^ dot(plan.auxiliary[1:], fresh)),
                             affine_dot(state.basis[:low], u))
            frozen = eta
            child = AffineState(state.shape+mode, q(state.origin),
                                tuple(q(x) for x in state.basis[low:]), v,
                                (*state.parameters, frozen))
        else:
            raise RuntimeError("unknown affine descent letter")
        expected = tuple(const(x) for x in self.plans[child.shape].prefix)
        require(child.basis[:-1] == expected, "affine public prefix mismatch")
        if not affine_is_constant(child.basis[-1]):
            require(child.live[-1][0] is None, "variable last direction has a root-bit coefficient")
        return child, frozen


def main():
    geometry = Geometry(8, 3)
    require(geometry.field.bits == 16 and geometry.tower[0]["trace_one"] == 32,
            "historical field compatibility failed")
    require(geometry.plans[""].auxiliary == (512, 1024, 2048), "outer auxiliary mismatch")
    require(geometry.plans["R"].auxiliary == (4096, 8192, 16384), "inner auxiliary mismatch")
    print("recursive_geometry module: k=8,a=3 compatibility passed")


if __name__ == "__main__":
    main()
