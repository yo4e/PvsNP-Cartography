# Research and verification log

We continued Issue 40 from its 054 two-factor identities. Three-factor Newton remainders handled disjoint, nested and repeated prefix flats at the first split. Direct symbolic division on the signed chain supplied a separate check on the B word, including the translated range expression and padding tautologies. For arbitrary mixed paths we switched to a bounded carry matrix across consecutive ranges of flag indices. A whole-interval input turns each denominator into a linear factor in a single affine coordinate. This made all required descendant rows accessible. We then turned the sufficient error count into an explicit deterministic mask-selection procedure. [Mathematical conclusion](conclusion.md)

Run each program with Python 3 (also with -B -O) and compare standard output byte-for-byte to its archived result:

| Program | Saved output | What is compared |
|---|---|---|
| check_transfer.py | transfer-results.json | Compact coefficients, Taylor patches, nonzero-denominator flags, empty carries, and linear quotient extraction |
| check_selector.py | selector-results.json | Every signed clause and range quotient on three chain sizes against monic division |
| check_triple.py | triple-results.json | Every translated triple in two small fields against Euclidean expansion, including triple poles |
| check_tower_paths.py | tower-path-results.json | Dense flag digits against recursive specialization of the true B in two full padded chain fixtures |
| check_chain_transfer.py | chain-transfer-results.json | The actual 5-state construction against dense B at every visited m=1 address, plus masked shared-address diagnostics |
| check_greedy.py | greedy-results.json | Balance of the explicit trace tests, weighted prefix scores, and exact pole correction under affine reads |

The integrated exact arithmetic test has 12,032 visits including both kinds of aliases. The independent dense path comparison has 73,984 visits across m=1,2; its m=1 visits overlap the integrated check. The little fixtures use reduced field slack and a=1 to test algebra; they do not instantiate the asymptotic soundness gap or measure the full growing verifier's V. One can inspect the error samples and the bounds at [the mixed-path calculations](tower-paths.md) and [the preserved failed alternatives](../../graveyard/055-uncorrected-quotients.md).
