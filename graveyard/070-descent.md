# Four discarded shortcuts in 070

## Protect the five functions one by one

**Attraction.** Lose at most five sets of bad directions. **Failure.**
On six bits take the five quadratics x₀xᵢ, 1≤i≤5. The cut
x₁+x₂=0 preserves all five degrees yet makes the first two
restrictions equal. In fact every normal kills a combination.
**Repair.** Protect all 31 nonzero sums. A seventh coordinate
would already furnish a safe direction in this example.
[Control](../expeditions/070-descent/geometry.py).

## Three occupied quarters imply a filled row and column

**Attraction.** Reuse the 32 survivors of 067 after removing the
two-cell lower bound. **Failure.** Direct enumeration with only
three occupied quarters per pair of tests gives **368** masks.
The first extra one in row-major bit order is 279, with bits
0,1,2,4,8. It marks just five cells. The two-cell rule was
essential for exact filling. **Repair.** The [two-subspace
argument](../expeditions/070-descent/full.md) needs containment
only. All 368 lie in a row and a column. Restoring the stronger
rule leaves exactly 32. [Transcript](../expeditions/070-descent/geometry.txt).

## Any nonzero trace multiplier works

**Attraction.** The quadratic is balanced by translation, so cutting
by an arbitrary linear hyperplane might seem harmless. **Failure.**
In the [specified basis](../expeditions/070-descent/upper.py)
Tr(3Y)=0 together with Tr(Y⁶⁵)=0 keeps 2080 positions, exceeding
2048. Here 3 denotes the polynomial-basis element X+1.
**Repair.** Tr(Y)=0 keeps 2016. For the wider statement use the
existential hyperplane choice of 066, with its separate count.

## Counting the eight labels by the weaker price

At k=5, K=64 and eight labels, four good costs of 62 and three
other costs of 88 give exactly 512, still permitted. The uniform
87K/64 relaxation is weaker still. The sum-free property alone
cannot finish this branch at a=3. With four good labels, adding a
fixed good one to the other three gives three different costs of
at least 94, raising the lower bound to 530. The [repaired
count](../expeditions/070-descent/full.md) also treats fewer good
labels.
