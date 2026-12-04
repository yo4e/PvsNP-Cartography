# Barrier and cost audit

The statements concern a fixed structured 3-CSP interface, its fixed recursive compiler, field metric and degree-bounded proof rows. The paper of Ben-Sasson and Viola provides the machine-to-source direction; a realization of these particular chain instances by one fixed machine is open.

Relativization: all lower bounds here compare finite sets, field polynomials or encoded constraints. There is no transfer to arbitrary oracle Turing machines and no argument distinguishing the two relativized worlds of Baker, Gill and Solovay.

Natural proofs: the counting argument shows small coverage of a specified set of decoded witnesses by low-degree root words. It supplies no efficiently recognizable, large property useful against general circuits. Storing the middle-degree tables costs order 2^k bits per row in this construction.

Algebrization: interpolation and ordinary root counts apply over the explicitly fixed finite field. There is no simulation of algebraic oracles or complexity-class conclusion. Passing a strict rejection gap is an existence statement here. No new deterministic counting time or nondeterministic hierarchy saving follows. See the [cost calculation](shared-lift.md) and [project barrier map](../../map/BARRIERS.md).
