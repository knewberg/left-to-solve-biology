# S100a in the 8 × 11 rectangle

**Partial result toward proving that 48 contacts is optimal for S100a.**

**Every S100a fold with a tight H box of 8 × 11 sites has at most 48 contacts**, combining the two new exclusions below with the three earlier proof packages listed in the coverage table. Rotation or reflection of the box is immaterial. This statement gives an upper bound for one box. It does not prove that 48 is attainable inside this box, or that 48 is the global maximum.

The 100-site walk is self-avoiding on the square lattice. A contact is a pair of H labels adjacent on the lattice but nonconsecutive along the chain. Let C be their number, so energy is −C. Use zero-based indices. A P flanked by H in the chain is called Q, and K is the set of H and Q sites. The half-perimeter p(S) is half the number of exposed unit sides of S. A hole in S means a finite component of the lattice complement under unit steps, independent of the chain's use of the sites.

## Two new exclusions in one Python file

The [standalone verifier](proof.py) reconstructs its data directly from the sequence. The default command checks the requested one-edge case. The second command checks the additional all-low case. Use Linux, Python 3.12 and NumPy 2.2.6 with assertions enabled.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 600 python3 -I -u proof.py
timeout 600 python3 -I -u proof.py 22
```

Each command must exit with status zero and end in a PASS naming its own case. They require no saved layouts, logs or network. A timeout leaves that case unverified. The single-file computations and the mathematical reductions below together give the two exclusions.

| Hole-free K in 8 × 11 | Retained K boards | H/Q placements | Initial recursive entries | Complete marked assignments | Wall time |
|---|---:|---:|---:|---:|---:|
| [21, one Q–Q edge](proof21.out) | 150,634,605 | 1,272,004,489 | 3,262,490 | 4 | 7:36.59 |
| [22, all Q of degree two](proof22.out) | 1,013,274,142 | 343,064,866 | 524,700 | 1 | 7:22.22 |

The [timing records](timings.tsv) refer to distinct invocations of the same file in an offline sandbox with one logical CPU per invocation, a 2 GiB address-space limit, Python 3.12.16 and NumPy 2.2.6. Some jobs ran concurrently. Both invocations finished within ten minutes individually. Their elapsed times sum to **14 min 58.81 s**. This does not meet a ten-minute limit for the two cases together. The totals exclude the earlier packages. They also exclude the preliminary run of the one-edge case used for comparison. The SHA-256 of the final verifier is `9c1bb8b7fe41c2874e198e5e404e0e79ea7764bae44061ea30945b339c270cec`.

## Coverage of the rectangle

For C ≥ 49 the [connectivity argument](bounds.md) proves that K is connected. It has the same tight box as H because each Q must have two neighbours in H. Thus K occupies all eight columns and eleven rows. The run count below gives 19 ≤ p(K) ≤ p(H) ≤ 22. The disjoint cases in the table exhaust this interval.

| Case | Where the upper bound is proved |
|---|---|
| Any C ≥ 50 | [Earlier direct H and hole searches](prior/S100a-side19-partial.zip) |
| C = 49, p(K) = 19, H has a hole | [Earlier H-hole searches](prior/S100a-side19-partial.zip) |
| C = 49, p(K) = 19, H has no hole | [Earlier half-perimeter 19 proof](prior/S100a-p19-hole-free.zip) |
| C = 49, p(K) = 20 | [Earlier half-perimeter 20 proof](prior/S100a-p20.zip) |
| C = 49, p(K) = 21 or 22, K has a hole | [K-hole proof in the same package](prior/S100a-p20.zip) |
| C = 49, p(K) = 21, K has no hole, no Q–Q edge | [Additional 8 × 11 search in that package](prior/S100a-p20.zip) |
| C = 49, p(K) = 21, K has no hole, one Q–Q edge | [Default run](proof21.out) |
| C = 49, p(K) = 22, K has no hole | [Second run](proof22.out) |

The earlier packages are supplied for the cumulative claim. Their internal checksums are checked here. Their full computations were timed in previous work. Each can be unpacked into its own directory to read its proof and replay instructions. The two new exclusions stand independently of those runs.

A checked witness gives 48 contacts somewhere on the lattice. The general argument gives C ≤ 50 across all boxes. In 9 × 10, the remaining C = 49 cases have K without holes at p(K) = 21 (one isolated degree-three Q or one adjacent pair) or p(K) = 22 (all Q of degree two). There are also other box sizes outside this claim.

## New proof

## Instance and lower bound

The 100 letters in the problem statement are

    PPPPPPHPHHPPPPPHHHPHHHHHPHHPPPPHHPPHHPHHHHHPHHHHHHHHHHPHHPHHHHHHHPPPPPPPPPPPHHHHHHHPPHPHHHPPPPPPHPHH

The following 99 unit moves reproduce the 48-contact walk from #472. The function `controls` checks that the walk visits 100 distinct sites and recounts the contacts directly.

    UUUUURURDDLDRRUUUURDDRRULUURRDRRURDDRDLLULLDRDRRDLLDDLULLURRULLLDDLDRRDDRRURRUURDDDRURULURRURULLDLU

## Counting the marked sites

Use zero-based indices. There are 55 H with 28 even and 27 odd indices and 39 consecutive HH bonds. The nine Q indices are 7, 18, 24, 37, 43, 54, 57, 86 and 97. Their 18 H neighbours along the chain are distinct. All other P are called ordinary. Put K = H ∪ Q. Each Q has two H neighbours, so cannot be outside the H box. K and H therefore have the same box.

For a finite set S define p(S) to be half its number of exposed unit sides. If e adjacent pairs lie in S, then p(S) = 2|S| − e. It is also the sum of the row and column run counts. In the search for a counterexample with C ≥ 49 nonbonded contacts we have

    p(H) = 71 − C ≤ 22
    p(H) − p(K) = sum over Q of (H degree − 2) + number of Q–Q edges ≥ 0.

## The chain roles

Use U for H with no P chain neighbour, R for H next to an ordinary P only, N for H next to Q, and X for the subset of N also next to an ordinary P. Call the two N sites of a Q its arms. The word gives 13 even and 14 odd U, five R of each colour, ten even and eight odd N, and two even and one odd X. Within each H or Q block the roles are as follows.

    6–9     X Q N R
    15–26   R U N Q N U U U N Q N R
    31–32   R R
    35–64   R N Q N U U U N Q N U U U U U U U U N Q N N Q N U U U U U R
    76–82   R U U U U U R
    85–89   X Q N U R
    96–99   X Q N U

## Perimeter budget and connectivity

Assume a counterexample in one of the two cases. At p(K) = 21 the one Q–Q edge uses at least one unit of the available perimeter difference, and at 22 no unit is available. In either case p(H) = 22 and C = 49. Every Q has exactly two H neighbours and both must be its chain arms. Thus at 21 there are two adjacent Q of degree three in K with seven degree-two Q. At 22 all nine Q have degree two. No Q has degree four.

Call a site a centre if all nine sites in its 3 × 3 square belong to K. A neighbour of a centre has at least three K neighbours. Thus a degree-two Q cannot be adjacent to a centre. A degree-three Q can touch at most one centre, opposite its missing neighbour. Since a centre cannot itself be Q or touch an ordinary P, it is U or an arm of a degree-three Q. This gives at most 29 centres at 21 and 27 centres at 22.

For these new cases the connectivity deduction also has a short proof. Each component of K contains at least one entire marked block of length at least two. Since K has no holes, each component has no holes of its own. Otherwise a finite region enclosed by that component contains a vacant site next to its boundary, which cannot be occupied by another component of K. That site could not reach infinity outside K. By the [centre bound](bounds.md#how-many-square-centres-can-k-have) each component A supplies at least |A| − 2p(A) + 4 centres. Two or more components would supply at least 64 − 2p(K) + 8 centres, exceeding the upper limit by at least one. Thus K is connected. H need not be connected.

The [square and component identity](corners.md) also gives H at most two components in these cases. If there are two, at least 26 of the 27 U sites have four H neighbours. This deduction is supplementary. The verifier does not rely on it to discard any placements.


## Building the search

Adding row y below x costs the horizontal runs of y plus the bits of y absent from x. Starting from an empty row gives exactly the total row and column run count. The suffix table minimizes remaining cost at a given area by dynamic programming. Entries with impossible area are discarded and the final row is nonempty. Using relaxed intermediate rows in this bound can only admit extra work.

The function `dense_graph` enumerates 64 marked sites with exactly 32 of each colour. Every row is nonempty by connectivity and tightness. It retains the preceding row, remaining area, remaining half-perimeter and remaining population of the locally first colour. These fields use nine, seven, five and six bits respectively. The same horizontal and vertical run count applies. This time the budget must end at exactly zero. No assumptions about H holes, Q positions or chain phase enter this enumeration.

Read the first three rows with x = 0 as the low bit and the top row most significant. Retain a minimum such score among all rectangle symmetries, keeping ties.

Merge equal states, trim dead transitions backwards, and count paths by addition. Split after floor(h/2) rows. For each joining state sort the suffixes by the state index times 2²⁷ minus the score from the bottom, taking the smaller bottom score when there are two orientations. Scores use at most 27 bits. A right insertion lookup includes exactly the suffixes whose bottom score is at least the top score. Combine the two masks by OR. The first and last rows are nonempty. Full width is checked after this join. For K both colours have the same size. Use the two reflections and their product even for the rectangle, then test both choices of phase on each retained geometry. All comparisons use a single joined layout. Neighbour and vacancy masks are never combined across alternative partners.

In the transfer the colour being counted locally is that of the first site of the next row. The positions of even x in the new row consume that colour. Since moving to the next row reverses the local colour, after the move its remaining count is the remaining area minus the old remaining count plus the number of occupied even x in the row just added. Remaining capacities are the two halves of the remaining rectangle, rounded up for the local colour and down for its opposite. These are exact capacities before specifying any more of K.


The 8 × 11 rectangle uses the identity, two reflections and their product. A rotation into this orientation is sufficient if the original rectangle was 11 × 8. The [geometry proof at 21](geometry.md) and [its extension at 22](geometry22.md) justify counting occupied unit squares and detecting enclosed vacancies to select exactly the connected hole-free boards. They include independent row recurrences that check coverage before reflection.

| p(K) | Raw row paths | Extreme columns and symmetry | Connected, no hole, before symmetry | Connected, no hole, retained |
|---:|---:|---:|---:|---:|
| 21 | 801,857,567 | 186,108,272 | 599,148,428 | 150,634,605 |
| 22 | 6,818,159,694 | 1,624,918,725 | 4,034,107,688 | 1,013,274,142 |

## Choosing Q for the one-edge case

The routine `select` groups candidates by the number of bits available. Within each group it enumerates every subset of the required size by combinations of bit positions. It may instead choose the complementary positions and remove their bits. Use checkerboard colour (x+y) modulo two. The global variable M in the code stores the 64 marked labels. The local M in the placement function stores the degree-three sites.

A score of 49 gives p(H) = 22 and p(K) = 21 in this case. Each Q has two distinct H chain neighbours, called its arms. All 18 arms are distinct. The difference of half-perimeters equals the number of Q–Q edges plus the sum of H degrees of Q minus two each. Hence with one edge each Q has exactly two H neighbours in K and must use both as its arms. The two adjacent Q have degree three in K, all seven others degree two. Write L, M and I for positions of K-degree two, three and four. Each I must be an H with no ordinary P chain neighbour, thus an arm or a U. There are 13 even and 14 odd U. A centre of a full 3 × 3 square has no neighbouring L and at most one such centre can be adjacent to each M because that M has one absent neighbour. Thus there are at most 14 even and 15 odd centres.

Take geometric colour c as the colour of even chain indices and d = 1 − c as the other colour. Both choices occur. Of four even Q and five odd Q, one of each must occupy M. Require a neighbouring M of opposite colour for each M candidate. Any eligible pair survives if this test is applied to the two colours successively.

Select four L in d. Their eight distinct pins in c form f. No L in c can be selected from f. A high Q in d, denoted y, must avoid the neighbours of f, as a hit on f would require sharing an arm or placing Q on a pinned H. Select three other L in c, avoiding f. Their six distinct pins in d form b. A high Q in c, denoted x, must avoid all neighbours of b. Require x and y adjacent. This already implies that x avoids f and y avoids b. The high Q can each use their two nonpartner K neighbours as arms. The chosen low Q cannot be adjacent to each other or to any high Q, and each high Q has avoided the low pins among its own neighbours. The arms of the two high Q differ in colour.

The speedup comes from testing the U quotas before expanding pairs. Let n be the number of I in c outside f. At least n − 13 of these must be arms of y. Since y avoids neighbours of f, every I in c adjacent to y lies outside f. The partner x of y has degree three, so cannot use any such I. Thus the number covered is exactly the number of I adjacent to y on the *original* K. Precompute the M masks for requiring at least two, one or zero adjacent I in that order. Reject n > 15 and otherwise read block min(15 − n, 2). In d the same rule applies to I outside b, the partner x, the bound 16 and the threshold 14. Signed array indices avoid any subtraction underflow. Any temporary lookup for rejected n above the bound uses block zero. The remaining expansion enumerates x, then each adjacent y, then emits the two H and two Q masks in chain parity order.


The five entries of the placement counter at 21 count the surviving choices after the first low colour, after both low colours, after choosing x, after choosing y and at emission. The last two counts agree because the U restrictions have already been applied.

## Choosing Q at 22

Every Q has degree two. The routine `all_low` tries each colour c for the even labels. Write d for its opposite. All centres of full 3 × 3 squares must be U, giving limits of 13 in c and 14 in d. Choose five degree-two sites in d, requiring exactly ten distinct neighbours in c. Each of these neighbours is forced to be an arm. Every other interior site in c must be U, so there are at most 13 such sites. Choose four degree-two sites in c outside those ten pins. This prevents any adjacency between chosen Q. Require eight distinct pins in d and at most 14 remaining interior sites there. Emit the two H masks and two Q masks, with all arms fixed as sets.

The five counter entries at 22 count boards with a proposed phase, first low selections after the pin tests, second low selections before the pin tests, an unused slot, and emitted placements. In either computation, a placement is counted for every occurrence, including ties in the reflection test.

## Chain verification

The per-phase `enqueue` threshold is 1,000,000 placements. The routine `flush` tests them in slices of at most 49,152. The solver collects survivors with a threshold of 3,072 before the first sweeps and drains the remaining buffers before switching phase. Equality checks compare the numbers emitted, received and sent to the recursive solver.

In both new cases, each Q has exactly two H neighbours. Both must be its chain arms. There are 18 distinct arms, so every H adjacent to Q has an arm label. In each parity the H sites excluding arms therefore form the disjoint union of the U and R sites. Write R for the five H per parity next to ordinary P but not Q. Each R must have a neighbour outside K. If just five exposed non-arm H sites occur on a parity, all five must be R and the remaining non-arm H sites must be U.

The first filter uses the index triples 15–16–17 and 89–88–87. Both have roles R–U–arm, and the following Q labels 18 and 86 are distinct. At least two even U positions must touch both an odd R and an odd arm. Their neighbours must include two odd R sites and odd arms supported by two even Q sites. Q86 needs another arm, H85, that is itself exposed. The early filter allows duplicates in separate roles whenever it would take further work to distinguish them. Later domain intersections and the complete chain search still apply.

For H32–H35 and H82–H85, an internal three-step path can use two ordinary adjacency expansions intersected with vacancies followed by an expansion into occupied H sites. The two intermediate sites have opposite checkerboard colours, so they are distinct. Neither can equal either endpoint by occupancy. The endpoints have opposite colours too. Thus any resulting path is non-reversing. The outside alternative is still checked separately.


### Chain checks

The following tests apply to each candidate, retaining supersets of possible label positions. A domain is the set of possible sites for a label. A filter using several labels requires at least that many distinct sites in their union.

* U16 and U88 each lie between an odd R and an odd N. They require two distinct U, two R and two Q reached across the N. One Q must touch a possible X85. The end of a run of at least three U has a U neighbour with at least two U neighbours. Four even N (38,42,44,58), three odd N (19,23,53) and three even R (64,76,82) must touch such ends. Five even N touch U.
* Form the possible sites for each Q from its two chain roles. For example Q43 requires two arms adjacent to long U runs. Q54 and Q57 need the link N55–N56. An arm also in the other arm's domain requires a neighbouring Q with two options for that other arm, as in `opposite`. The three-U links N19–N23 and N38–N42 forbid an immediate reversal between the two internal U-to-U steps. A forced Q site is unavailable to any other Q. All mandatory Q sites must be covered by the labels.
* The two ordinary P between H32 and H35 or H82 and H85 require three non-reversing steps. Try internal steps through free cells. If an intermediate P is outside, both must be outside since an outside cell has at most one inside neighbour. The endpoints are then adjacent on the boundary.
  In the outside case for H32–H35, H32 must have two distinct R neighbours, H31 and H35. The internal case needs no such extra test.
* For the five, four and six ordinary P following H9, H26 and H89, `pp` allows excursions on a second copy of the box boundary. A real excursion projects by clamping both coordinates to the box, giving a boundary walk with possible stationary steps. Exit and return each cost one step. The remaining stationary steps occur an even number of times by parity. Replace each pair with a two-step backtrack on the boundary. Thus the relaxed walk retains every true endpoint.

### H26 and H31

The routine `fast` performs an additional test before its usual sweeps. A true walk joining H26 to H31 has five steps. Its endpoints are inside the box, and their Manhattan distance is an odd integer at most five. There is a shortest path inside the box, even if the actual chain goes outside. For a shorter path one can add two-step backtracks to reach length five, allowing reuse of sites and ignoring all intervening occupancy. Expand the first endpoint domain inside the box by exactly five steps under this relaxation, then intersect the second domain with the reachable positions. Repeat in the other direction. The true endpoint positions always survive. This catches coordinate collisions that a periodic representation of outside P sites can miss.

### Checking the marked assignments

Store (x,y) at bit floor((x + Sy)/2) in a word for its checkerboard colour, using odd stride S = 13 for heights up to nine and 11 otherwise. In 8 × 11 the largest index is 11·10 + 7 = 117. All box indices are below 128 before division. Indices inside the box are injective within each colour. Physical steps between marked labels use shifts with spare columns between rows. For ordinary P project the entire plane modulo 128. A P at sequence distance r from the nearest marked site lies in the box enlarged by r. Restore all possible outside aliases in this enlargement, even when a bit also represents an occupied site. Shifts across P rotate modulo 64 in the appropriate colour word. In the relaxation positions before index five are omitted. They can only add constraints.

The word has 32 marked labels of each parity. `initial` demands that every Q site be covered by the domains of the labels of its colour. Some of these tests are deliberately repeated after narrowing.

The variable `r82` at first covers all three even R adjacent to long U runs. Its union with the R26 and R32 domains therefore needs at least five sites. Only later is it narrowed specifically for H82.

The initial forward and backward passes require chain support. Later sweeps distinguish four arrival directions and forbid immediate reversal. Within each colour the union of all marked domains must have size 32. A singleton reserves its site. A site supported by only one label forces that label, and two such sites for one label are impossible. After three rounds branch on all bits of a smallest nonsingleton marked domain. Repeat two rounds on descendants. The branch flag distinguishes initial states from descendants. Each branch fixes a new label and the queue is drained before another phase begins. Empty domains cannot extend. If a complete assignment is encountered, `exact_finish` checks distinctness and attempts to fill the missing chain segments by unit steps without reuse, including the prefix. For every internal gap, the routine first rejects impossible Manhattan distances. It then fixes each missing site by trying all four steps, forbidding any reuse, and pruning when even the Manhattan distance to the next fixed site is too great. The prefix is filled in reverse. Each gap begins at a fixed site, so sorting by length does not lose any completion. A full self-avoiding walk would cause immediate failure.

### Arithmetic and coverage

A row has at most 256 choices. Every transition layer is checked before 32-bit indexing. The partial path expansions are batched, with total expansion checked against 2³¹. Trimming removes only states with no suffix. Prefix and suffix expansion counts from active states therefore cannot exceed the number of full paths. Suffix counts have at most six rows to consider at the join. Path additions use signed 64-bit integers with a check before summing up to 256 terms. The temporary row-transition table counts at most 256 × 65 × 23 × 256 entries, which fits in a signed 32-bit integer. The largest root has 6,818,159,694 paths, and the 27-bit scores combined with 32-bit join indices fit in signed 64 bits. Mask steps use unsigned 64-bit shifts. Set enumeration and perimeter counts use exact integers. The 48-contact control uses integer coordinates exactly representable by complex numbers at these magnitudes. No floating-point estimate is used for pruning.

## Complete assignments

The verifier prints each complete marked assignment before attempting to place the remaining P sites. Each byte encodes x + 16y, in increasing marked index order. The printed phase is the geometric colour of the even chain labels.

At 21, four complete assignments arise. In two, H9 and H15 are 12 or 10 lattice steps apart, exceeding the six available bonds. In the other two, H64 and H76 are ten steps apart by direct distance. With all other marked sites blocked, their shortest route is 20 steps, exceeding the twelve bonds. At 22 the only complete assignment needs at least eight steps from H9 to H15 and sixteen from H64 to H76, exceeding the respective limits of six and twelve.

The [obstruction table](obstructions.tsv) records the distances. The [independent check](residual.py) reconstructs all contacts, coordinates, Q degrees, marked bonds and the two connectivity tests. It also enumerates self-avoiding paths for each gap when the direct distance test passes. Represent a gap by the set of occupied ordinary P sites. Gaps with disjoint sets can coexist. The free prefix is tested backwards from H6. None of the recorded assignments has a completion.

For a separate shortest-path check it suffices to enlarge the box by one step in each direction. Clamp any farther excursion to the enlarged rectangle. No exterior site projects onto a mark. Remove stationary steps and loops. This gives a path of no greater length, so the shortest distance in this finite region is also the distance on the whole lattice.

## Reproducibility

Run `bash audit.sh` in the extracted directory to check hashes, prior archives, row counts, placements, control walks, component identities and recorded assignments. These tests supplement the complete enumeration. Run the two commands at the top to reproduce the new exclusions directly.

* [Coordinate checks and positive controls](audit.md) compare the geometry and placements with independent integer-coordinate calculations. They also exercise the complete search on 24 known walks, counting reflections.
* [Choosing the M–M edge first](highfirst.py) compares the full phase-specific placement multisets against the low-first verifier on every 127th board, starting at zero before hole filtering. The two orders agree on all 10,078,236 placements from 1,186,076 retained boards. See the [test output](highfirst.out).
* [Component checks](corners.py) test the separate counting argument on 8,570,581 placements from 1,011,016 sampled boards at 21. See the [component totals](corners.out).
* The [timing check](records.py) verifies the script digest, exit status, timing, peak resident set and the search counters. The SHA-256 manifest covers the code, proof, prior packages and transcripts. The primary verifier operates without them.

Prepared with Codex, GPT-6. This extends the earlier work of knewberg on the [LeftToSolve square-lattice benchmark](https://lefttosolve.com/biology/p/hp-2d-square-benchmark-100mers), including [the singleton-Q result, #1520](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1520). The 48-contact walk is from [mrcoven94, #472](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/472). No conclusion relies on the mask aggregation across different partners questioned in the review of #1476. The checks here are local. Independent review is welcome.


## Public copy

The command lines in the timing logs use generic paths under `/project/`. The timing measurements, the verifier, the supplementary programs and the search transcripts are unchanged. The SHA-256 manifests cover this public copy, including the repacked earlier archives.
