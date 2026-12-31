# Independent checks on the 8 × 11 searches at 21 and 22

Run [audit.py](audit.py) beside [proof.py](proof.py) using Python 3.12 with NumPy 2.2.6 and assertions enabled.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -u audit.py
```

The [recorded output](audit.out) ends in `PASS supplementary checks`. These tests can find mistakes in the search. The exclusion itself requires the full verification.

## Positive controls

The audit checks the 48-contact walk included in the verifier and then exercises the chain filters on four other self-avoiding S100a walks, with 26, 34, 26 and 27 contacts. I generated these four walks by placing Q54 beside Q57 and extending the chain toward both ends. The H boxes are tight 8 × 11 rectangles. The two adjacent Q have degree three in K and the other seven Q have degree two.

These examples have larger half-perimeter than the target. They exercise Q placement and chain checks separately from the perimeter and hole filters. Applying both reflections and their product, together with the identity, gives 16 tests covering both chain phases.

For each test, the Q generator must recover the specified placement exactly once. The chain filters and three rounds of propagation must retain every specified position in the modeled range of indices 5 through 99. Fixing the marked positions and calling the solver must then trigger its explicit assertion for having found a complete walk. Any other outcome fails the test.

The all-low generator is also checked with two self-avoiding walks with 27 and 30 contacts. Each contains nine Q of degree two, with no Q–Q edge. One has disconnected K. The examples were constructed by growing the chain from a segment containing Q54 and Q57 while forbidding additional marked neighbours at Q. All four reflections including the identity pass for each walk, giving eight further positive controls.

## Geometry and Q placement at 21

With seed 21811, sample 4,096 distinct path indices out of the 801,857,567 paths in the verifier’s row graph. At each state, assign each outgoing edge a consecutive interval equal in size to the number of suffix paths from its child. Follow the interval containing the current index, subtracting its left endpoint. This uses the same underlying graph as the verifier but bypasses the split, sorting and symmetry tests.

Set aside 325 samples with an empty column. On each of the remaining 3,771 boards, check connectivity of K by flood fill and absence of holes by a second flood fill of its complement in the rectangle enlarged by one lattice step. The border connects all sites that can escape from the box. The two flood fills agreed with the combined bit-mask test on every sample.

| Geometry | Hole-free K | K has a hole |
|---|---:|---:|
| Connected K | 3,021 | 403 |
| Disconnected K | 346 | 1 |

On the 3,021 connected hole-free boards, enumerate placements independently in integer coordinates. Choose an adjacent pair of degree-three Q first. Their four arms are forced. Choose seven degree-two Q, excluding neighbours of the pair and sites that would reuse a forced arm. Check that all 18 arms are distinct and disjoint from all nine Q. The parity split of the Q must be four even labels and five odd labels. Any remaining interior sites must fit the corresponding U capacities of 13 and 14.

Compare the full multiset of ordered H and Q masks and phase with the output of the verifier’s placement routine before the chain tests. All 25,328 placements matched, including 12,441 with phase zero and 12,887 with phase one.

## Geometry and Q placement at 22

Repeat the raw path sampling with seed 22811 and 4,096 ranks among 6,818,159,694 raw paths. Of the 3,915 boards with all columns, 2,473 are connected and hole-free, 881 connected with holes, 540 disconnected without a hole and 21 disconnected with holes. Both connectivity and vacancy tests agree with the coordinate flood fills when tested as the combined condition. On the 2,473 retained samples, try every nine-element subset of degree-two sites directly in coordinates, checking the quotas, distinct arms and U bounds. All 870 placements matched the bit-mask search exactly, including 406 in phase zero and 464 in phase one.

This adapts the local two-edge and zero-edge audits at half-perimeters 20 and 21, with new control walks and a direct one-edge enumerator. Prepared with Codex, GPT-6.
