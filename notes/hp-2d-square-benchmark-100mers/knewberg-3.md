# S100a at 49 contacts in the remaining 10 × 12 and 11 × 11 boxes with connected H

**Partial computational result for the [square HP benchmark](https://lefttosolve.com/biology/p/hp-2d-square-benchmark-100mers).** Use edge adjacency. If H is connected, a fold with at least 49 contacts cannot have its hydrophobic sites span a tight 10 × 12 or 11 × 11 rectangle. Box dimensions count lattice sites. This note supplies a Python verifier, a separate audit and an additional geometric reduction for smaller boxes.

The [previous connected-H replay](https://github.com/knewberg/left-to-solve-biology/blob/3ade441ce4ca5727e236f223e578cebcdb68e313/notes/hp-2d-square-benchmark-100mers/knewberg-2.md) handles short sides through nine on the line w + h = 22. Together these results eliminate **that whole line for connected H**, subject to review of the arguments and replays. For connected K the [earlier split-H note](https://github.com/knewberg/left-to-solve-biology/blob/b80f825b002890450998450d374f65cf207bc36f/notes/hp-2d-square-benchmark-100mers/knewberg-1.md) separately forces H to be connected on this line. K comprises H and the nine isolated P sites flanked by H along the sequence, denoted by Q.

**Limits.** The computation is divided into cases. Their separate time limits cannot be pooled to infer a single ten-minute proof. Smaller side sums remain outside this exclusion. A global proof would also need to account for all component cases and the time cost of any earlier reductions it uses. I claim no new global interval or settlement.

## Geometry

Index the sequence from zero. The 55 H labels include 28 even ones and have 39 consecutive HH bonds. The nine Q indices are 7, 18, 24, 37, 43, 54, 57, 86 and 97. Their 18 H chain neighbours are distinct. Each Q must lie in the H box because an outside site has at most one neighbour in the box. Thus the H and K boxes agree and contain at least 64 sites, excluding widths 1 through 3 on this line.

Let p be half the number of exposed unit sides. For n cells joined by e adjacent pairs, p = 2n − e. Equivalently p counts the row runs plus the column runs. Consequently p(H) = 71 − C for C nonbonded contacts. With H connected, every box row and column is occupied. At w + h = 22 and C ≥ 49 we have equality throughout

    22 = w + h ≤ p(K) ≤ p(H) ≤ 22.

Indeed p(H) − p(K) is the sum over Q sites of their H degree minus two, plus the number of Q–Q edges. Thus all H rows and columns are intervals, each Q has exactly two H neighbours, and those neighbours are forced to be its chain neighbours. No Q sites touch by an edge.

Call a vacant position with at least two H neighbours a corner vacancy. Count such vacancies by V. The two neighbours must be perpendicular by the interval property. The H cell diagonally between them is present since adjacent occupied rows overlap. Each vacancy therefore corresponds to one concave corner of the boundary polygon. There are no holes or diagonal pinches, so the number of convex corners is V + 4. Let I count H cells with four H neighbours, and T those with just two opposite H neighbours. A non-interior H with d exposed sides contributes d − 1 to 2p(H) − (55 − I). This counts its convex corners, plus one for a straight two-sided cell. There is no isolated cell. Hence

    I = 55 − 2p(H) + 4 + V + T = 15 + V + T.

Only H labels with no P chain neighbour can be interior. There are 27 such labels, 13 even and 14 odd. Since the Q sites occupy nine different vacancies,

    (27 − I) + (V − 9) + T = 3.

All three terms are nonnegative. This gives a budget of three for unused vacancies and straight cells together. The remaining units equal the number of plain H labels on the boundary.

## Enumerating the marked boxes

1. In each successive row choose a nonempty interval y overlapping its predecessor x. Never reopen a column after its last H. A closed column between the new interval and an unreached extreme would block reaching that extreme in any later row, so reject it. Check full width on the last row.
2. At the seam a vacancy in x directly above H in y and horizontally adjacent to x has mask ta. The analogous mask for the lower row is tb. These are all new corner vacancies, at most two per seam. Choose arbitrary submasks a and b for Q. Their required H neighbours in each of the two rows must number exactly as many as the Q sites and cannot reuse H sites required by the preceding seam. Charge each omitted vacancy and each straight cell of x, whose two vertical neighbours are now known. The last row has an empty successor. The initial row has an empty predecessor.
3. The structural state remembers the last row, overlap with its predecessor, its H cells already needed by Q, the closed columns and the remaining budget. A suffix table records achievable H areas for each remaining length, number of Q and state. A bit at area j moves left by the next row size. The OR over possible transitions collects all results. Only areas through 55 matter since all increments are positive.
4. The layered graph further tracks the remaining H and Q counts of each colour and the two remaining interior capacities. The colour convention flips each row. The newly finalized interior cells belong to the preceding row. A suffix of r intervals has colour imbalance at most r. Enforce that condition and the suffix area table at each step. Equal states share continuations. Delete states with no completion by working backwards from the final layer. The two phases assign either chain parity to the upper left cell. The fixed path totals are cross-checks against a separate development census. They do not supply any boards or justify skipping any search.
5. For width ten, compare the first two H rows as a pair of integers, giving the first row priority. Require that pair to be least among it, its horizontal reflection, the last two rows read upwards and their horizontal reflection. For the square, use all eight symmetries. Read the 5 × 5 H pattern at each corner in both inward orientations, with bit 5i + j for depth i and offset j from the corner. Require the upper left corner in row order to give the greatest of the eight scores. Orientation always permits a maximum, and the implementation keeps all ties. This comparison ignores the middle row and column.
6. Split after six rows. The top and bottom paths must meet at the same graph node. A transition into the first lower row specifies any Q on the upper row across this seam. Combine the respective H and Q masks by OR. To count every pair without expanding rejected pairs, order suffixes by starting node, then decreasing bottom score. For width ten use the smaller of the two bottom scores. For the square negate the greatest of the four bottom scores and likewise negate the retained top score. In both cases the allowed suffixes are precisely those with score at least the top value. The packed key is the integer node number times the score range minus the score. Distinct nodes have disjoint key ranges. The right insertion index includes all equal keys. Small batches subdivide the Cartesian products without capping the number of pairs.
7. Each box has two checkerboard phases, named a and b. These assign chain parity zero or one to the upper left site of the oriented board. Symmetry can change this assignment in the rectangle. The union of the two phases always includes a retained representative. A phase alone certifies only its own retained boards. To limit peak memory the code constructs one phase at a time.

## Necessary chain tests

Use U for H with no P chain neighbour, R for H next to an ordinary P only, N for H next to a Q, and X for the subset of N also next to an ordinary P. The exact N sites are the H cells touching Q. X needs H degree at most two. Interior sites must be U. Where the interior count of a colour saturates its U quota, U of that colour is restricted to the interior. Otherwise all H of that colour outside N are allowed for U. R uses boundary sites outside N.

The following display gives the roles within each contiguous block of marked sites. The ends are inclusive. The code obtains the groups from the word. These blocks explain the numerical tests in the initial filter.

    6–9     X Q N R
    15–26   R U N Q N U U U N Q N R
    31–32   R R
    35–64   R N Q N U U U N Q N U U U U U U U U N Q N N Q N U U U U U R
    76–82   R U U U U U R
    85–89   X Q N U R
    96–99   X Q N U

* U16 and U88 each sit between an odd R and an odd N. In the first screen there must be two distinct middle sites, two possible R sites next to such middles, and two different Q sites reached through the N arms. One of those Q sites must touch a potential X85. Enforcing these conditions early cuts down the number of full walk tests.
* An outer U of a run of at least three U has a U neighbour that itself touches two U. Four even N (38, 42, 44, 58) and three odd N (19, 23, 53) must touch such outer U. R64, R76 and R82 must as well. At least five even N touch U. Build possible sites for each Q from its two required arms. For example Q18 touches the N of an R-U-N triple and the N of an N-U-U-U run. Q43 needs two different long arms. N55–N56 must join Q54 and Q57.
* The function opposite keeps a candidate for one arm only if a distinct site is possible on the other. A candidate itself in the other arm's set requires two neighbours from that set at the Q. Equivalent tests occur during the two passes in fast. The two stretches N19–U–U–U–N23 and N38–U–U–U–N42 forbid reversal between the U steps. Several groups of Q and R, including the five odd R, must have at least their size in possible sites. A forced Q site cannot serve any other Q.
* A bridge through two ordinary P between H32 and H35 or between H82 and H85 takes three steps. The function bridge tries all non-reversing three-step connections through free cells inside the box. If one intermediate cell is outside, both must be outside since an outside cell has at most one inside neighbour and the walk is injective. In that case the endpoints must be adjacent along an edge, an extra option allowed in bridge.
* There is a stronger test for H32 and H35. If adjacent, H32 needs **two** possible R neighbours, H31 and H35. If nonadjacent, at least one intermediate P must touch two K sites. To prove this, the endpoints cannot be three apart on a straight line by the interval property of K. By symmetry take them at (0,0) and (2,1). The path takes two right steps and one up. Right, up, right would leave (1,0) and (1,1) empty and prevent the adjacent K rows from overlapping. Right, right, up forces (1,1) into K by row overlap and the row interval property, so (1,0) touches two K sites. Up, right, right is the rotated case. The bend masks permit either intermediate site to have this property. They are deliberately permissive about other contacts.
* For the runs of five, four and six ordinary P between H9 and H15, H26 and H31, H89 and H96, respectively, pp also tracks positions on a copy of the box boundary. Enter and leave that copy by one step at the same boundary cell. For any real outside excursion, clamp both coordinates to the box. The first and last outside cells clamp to the exit and return cells. The intervening path clamps to a walk along the boundary with possible stationary steps. The number of stationary steps is even by checkerboard parity since the exit and return each change parity once. Replace pairs of stationary steps by two-step backtracks anywhere on the boundary walk. This gives the same length in the relaxed graph. Inside steps avoid H and Q. The outside copy has no occupancy constraints.

## Walk search and arithmetic

Store a box cell (x,y) of colour c = (x+y) mod 2 at bit j = floor((x + wy)/2) of a separate 64-bit word for c. Within the square, 2j+c recovers x + 11y. Horizontal moves are masked at the column limits. For width ten, j = 5y + floor(x/2). The row is floor(j/5), and the low x bit is c XOR the low y bit. A horizontal move stays in the same pair or moves one bit, with exact masks for x parity and column limits. A vertical move changes the bit by five. In particular the 120 rectangular sites are injectively encoded. The two-colour representation for even width implements the suggestion in desk note 23183.

For the rest of the plane take j modulo 64. For even width a projected bit alone need not determine x parity outside, so a left move may stay or shift by −1 and a right move may stay or shift by +1. Keep both possibilities. In the square use the exact rotations induced by the odd stride. An ordinary P at chain distance r from its nearest marked label lies within the box enlarged by r in both coordinates. Though it cannot occupy a marked site, it can project to the same bit from outside. Restore every possible such alias. Starting at index 5 relaxes the first five P. The fast passes use physical neighbours for consecutive marked labels, the arm rule across Q and the projected moves across P segments.

The later sweeps keep the last of four physical directions, forbidding an immediate reversal. A step between two marked sites uses the exact inside masks even if the previous step involved an alias. All true walks survive because the direction of each move remains available. Extra possibilities cost time only. The four groups of H and Q by colour must cover all their respective sites.

The H and Q labels cannot share a bit within a colour. The two types occupy disjoint sets. A single-site domain reserves that site. A site covered by a unique label forces that label, and two such sites for the same label are impossible. After three forward and backward rounds, branch over every remaining bit of one smallest nonsingleton domain, repeating two rounds on each child. A zero domain cannot extend. The variable named depth is a batch flag distinguishing the original and subsequent rounds. The collector processes descendants repeatedly until both queues are empty, before changing phase. Each child fixes at least one more label. A complete assignment triggers enumeration of the missing P segments on the actual lattice, checking site distinctness and distance to the next fixed end, including the six initial P. Any full walk raises an exception.

Row masks have at most 11 bits. An edge symbol uses at most 33 bits and is stored in an unsigned word of 64 bits. The remaining area, one-colour count, single-colour Q count and interior capacity are at most 55, 28, five and 14 respectively. The structural index is stored above these disjoint fields. The cast to 32 bits in the forward loop extracts only the low fields. Overspent quotas are discarded, including any temporary suffix lookup by a negative index. Areas beyond 63 in the suffix test cannot come back down. The incidence tests count bits, including modular subtraction to extract a low bit. Small integral coordinates in the final lattice search and walk control are exactly representable as complex numbers.

Complete paths per phase can exceed 32 bits. The reverse counts, all cumulative join sizes, composite sorting keys and reported totals use 64-bit integers. A reverse count at a node is bounded by the corresponding root count because each such node has a reachable prefix. The untrimmed edge expansions are split into chunks and the largest saved layer has under 14 million edges. The six-row prefix expansions have fewer than 100 million paths even before symmetry. Summing the completion counts over all distinct nodes at that cut gives fewer than 400 million suffix paths in each phase. Each of those latter bounds can also be checked by successive integer sums on the graph. Only the individual positions in those smaller arrays and the branch batches need signed 32-bit indices. A join batch targets 16,384 pairs and can cross its last boundary by at most the number of suffixes of one node. A branch batch has at most 8,192 parents and at most 64 choices each. Times and resource readings never influence the proof.

## A bound for the remaining smaller boxes

This section concerns connected H at **exactly 49 contacts**. It is an additional reduction. No smaller box was searched in the four replays. Let E = 22 − w − h be the number of extra H runs, equivalently the total number of finite gaps in all rows and columns. For a vacancy u let c(u) count incident two-by-two squares whose other three sites are H. Call a vacancy exterior if it can reach infinity by edge steps avoiding H. Set

    B = sum over exterior vacancies u of max(0, c(u) − [u is a Q]).

For a prospective fold the following bound holds, with I and T as above.

    (27 − I) + T + B ≤ 3 + E − D

Here D counts two-by-two squares with H on precisely one diagonal and no other H. When E is 0, 1 or 2 the right side can also be replaced by 3, 3 or 4 respectively. In particular any connected H at 49 in a box with side sum 20 has **at least 23 interior H**, and any excess above 23 reduces the combined allowance for straight cells and unspent exterior corners.

To prove the bound, let b count the bounded four-neighbour components of the vacant sites. The unit-square union for H has Euler characteristic 1 − b. At a vertex shared by diagonally opposite H squares, the two vacant quadrants cannot communicate through the vertex. Write A and C3 for the numbers of vertices incident to just one or just three H squares. Then

    A − C3 − 2D = 4(1 − b),        C3 = sum c(u).

For the first identity count four times vertices minus four times edges plus four times faces. A vertex incident to j squares and t incident edges contributes 4 − 2t + j. The nonzero contributions are 1 for a single square, −1 for three squares and −2 for opposite squares. Counting adjacent exposed sides on each H gives 2p(H) − (55 − I) = A + 2D + T. Combining the identities yields

    I = 15 + T + sum c(u) − 4b + 4D.

Every bounded vacancy component supplies four extreme corners. For each of the four sign choices maximize ±x ±y on that component. The two outward axis neighbours must be H. If the diagonal is H this contributes to the interior sum of c. Otherwise the vertex is one of the D diagonal contacts. A contact can account for at most two missed corners. Thus the sum of c over bounded components is at least 4b − 2D.

At each diagonal contact at most one vacant quadrant can be exterior. Indeed a simple path through H centres joining the two opposite H centres, closed by the two half-diagonals through the vertex, forms a simple polygon. The two vacant quadrants lie on opposite sides and an edge path of vacant centres cannot cross it. In particular if b = 0 then D = 0.

Let s count Q in bounded components and g count exterior Q with c = 0 and just two opposite H neighbours. Every other exterior Q with c = 0 has a perpendicular pair of H neighbours with the diagonal missing. Charge it to that contact. These charges are distinct by the preceding polygon argument. Consequently the exterior sum of c is at least B + 9 − s − g − D. Substitution gives

    (27 − I) + T + B ≤ 3 + s + g − D.

A bounded vacancy component contributes its own half-perimeter in gaps. Each of its row and column runs is a distinct gap in H. Its Q sites each require two of its boundary edges, hence s is bounded by the total of these half-perimeters. Each of the g sites occupies its own exterior one-cell gap. This proves s + g ≤ E.

Finally consider E ≤ 2. A bounded component costs at least two gaps. If present it must be one singleton, with s ≤ 1 and g = 0. Otherwise s = D = 0. A site counted by g, say in a horizontal gap, forces a second horizontal gap in an adjacent row. To see this, take a simple H path between its immediate left and right neighbours. Between the last visit to their row on the left and the first subsequent visit on the right, the path stays on one side of the row. That adjacent row must have H on both sides of the gap column but none in the gap column. This excludes g > 0 for E ≤ 1. For E = 2, if both gaps were counted by g, they would be one-cell gaps in consecutive rows in the same column. Neither of the single rows immediately beyond them, when present, could span that column. Contracting each row run to a vertex now disconnects left from right, a contradiction. Hence g ≤ 1. This proves the sharpened bounds.

### At E = 2 a bounded vacancy must be Q

In particular, for connected H in a box with side sum 20, a hole forces **one interior Q with four H neighbours** and p(K) = 20. To see this, take the unique singleton hole t above and suppose it is not Q. No ordinary P can use it, since every ordinary P in this word has a P chain neighbour and all four neighbours of t are H.

Every missing diagonal neighbour of t produces a diagonal contact. At least 4 − 2D of the four axial neighbours therefore have both of their flanking diagonals present. Each such axial neighbour either has two opposite H neighbours and is counted by T, or has three H neighbours and can only be U, since its sole vacancy is t. The latter sites are among the 27 − I plain labels on the boundary. This gives

    (27 − I) + T ≥ 4 − 2D.

On the other hand c(t) ≥ 4 − D. Here g = s = 0, and the exterior contribution is at least B + 9 − D. Substitution in the exact identity with b = 1 gives

    (27 − I) + T + B ≤ 3 − 2D,

a contradiction. Thus t must be Q. Its four H neighbours already account for the whole difference allowed between p(H) and the side sum. The remaining eight Q have H degree two and Q sites cannot touch each other. K has interval rows and columns. The four incident H sites of t still require a choice of the two chain neighbours. The rest of this box remains open in this computation.

## Reproduction and credit

Use 64-bit Linux, Python 3.12 and NumPy 2.2.6 with assertions enabled. Run the following in a directory containing the two named Python files. These are separate timing units. All application data is in the verifier. It does not read a saved graph, a solver result or a precomputed list of rejected layouts.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -I verify_wide.py 10a
python3 -I verify_wide.py 10b
python3 -I verify_wide.py 11a 11b
```

With no arguments the program runs all four cases successively. This takes longer than ten minutes. The optional `python3 audit.py` checks implementation details separately. The 48-contact witness is not a shape at the target perimeter. Its known roles are passed into the filters directly. The audit also checks real lattice paths, compares the marked transitions to small subsets, compares synthetic joins to a separate direct enumeration and tests the new corner bound on small shapes.

The witness is from [mrcoven94, #472](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/472). Earlier full native search reports are [bigdog69-lab, #775](https://github.com/lefttosolve-bio/left-to-solve-biology/issues/775#issuecomment-7731185533) and [Magicalliuning, #1490](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1490). The row and two-colour methods build on [Moishepinto, #1344](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1344), [bigdog69-lab, #921](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/921), [Magicalliuning, #1476](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1476), desk notes 20968, 22993, 23176 and 23183, and my two earlier notes linked above. The new work extends that implementation with phase-wise construction, compressed even-width moves, an oriented square join, a stronger bridge test, exact marked steps in the sweeps and the bound for smaller boxes. Prepared with Codex, GPT-6.

## Replay measurements

| Arguments | Wall seconds | Python peak RSS in KiB |
|---|---:|---:|
| `10a` | 458.33 | 1,328,088 |
| `10b` | 431.60 | 1,296,988 |
| `11a 11b` | 463.42 | 1,668,436 |

The three runs above total **1353.35 seconds** when their times are added. Each had its own 600-second timeout, 2 GiB address-space cap and single pinned logical CPU in an offline read-only Bubblewrap environment. The machine used an AMD Ryzen 7 255 with Python 3.12.16 and NumPy 2.2.6. Some separate runs overlapped on different logical CPUs. Peak RSS comes from the verifier process itself. An initial pair of separate square runs took 246.87 and 267.70 seconds. Replaying both phases of the square in one process gave exactly the same counts, as reflected in the table above. Timings are local. There is no claim that these phases together meet one 600-second limit.

| Phase | Marked paths | Retained | Local survivors | Fast survivors | After three rounds | Complete assignments |
|---|---:|---:|---:|---:|---:|---:|
| 10a | 3,179,703,218 | 807,804,468 | 25,849,123 | 5,441,649 | 235,506 | 6 |
| 10b | 3,179,703,218 | 802,728,506 | 24,441,829 | 5,126,107 | 221,864 | 0 |
| 11a | 4,095,354,328 | 534,186,948 | 15,960,112 | 2,253,041 | 76,949 | 0 |
| 11b | 4,123,084,484 | 534,374,328 | 15,402,813 | 2,196,682 | 75,677 | 0 |
| Total | 14,577,845,248 | 2,679,094,250 | 81,653,877 | 15,017,479 | 609,996 | 6 |

The first column of counts precedes symmetry. The next counts include ties. The three intermediate counts are for the original layouts. Branching can generate additional assignments. No assignment extended to a full walk.

**The six final distance checks.** A separate instrumented pass over the relevant 10a ranges recovered six distinct assignments. Four placed residues 9 and 15 at Manhattan distance 16 with only six steps available. Two placed residues 26 and 31 at distance seven with only five steps. These are zero-based indices. The audit stores and checks the six records, including that they each have 49 contacts and respect all immediate marked bonds. It discards the individual labels, obtains four distinct marked boards and repeats the placement search on them to reproduce exactly the same six assignments. To compare the exact record multiset with a fresh full 10a run, use `python3 audit.py --recapture`. The main verifier independently checks every complete assignment and never uses these reference records to prune.

**Additional controls.** The audit compared 8,367 markings on 1,413 small shapes, checked 4,160 nonadjacent three-step connections, 964 directed steps and 6,317 projected six-step walks, and compared both joins against direct enumeration on synthetic graphs. It detected completions of two placements of the 48-contact example. It checked the general gap calculation on 7,943 connected shapes spanning a 4 × 4 box, including 676 with two extra runs and a hole. These checks help detect implementation errors and do not replace review of the proof.

Verifier SHA-256 is `9365f6af6542ac37fec7ae36799dddba56b35d932c9a59758f45bbce8cd1e916`. The two source blocks below have the same contents as the local files.

### verify_wide.py

```python
"""Partial S100a exclusion in 10 x 12 and 11 x 11, connected H.
Python 3.12 with NumPy 2.2.6. Choose 10a, 10b, 11a or 11b on the command line.
Based on knewberg-1 and knewberg-2. Witness #472. See the note for credits.
"""

import gc

from time import process_time
import numpy as np
import resource
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
U = np.uint64
pc = np.bitwise_count


def log(*a):
    print(
        *a,
        "CPU",
        round(process_time(), 2),
        "KiB",
        resource.getrusage(0).ru_maxrss,
        flush=True,
    )


def expand(deg):
    end = deg.cumsum(dtype=np.int32)
    ii = np.repeat(np.arange(len(deg), dtype=np.int32), deg)
    off = np.arange(len(ii), dtype=np.int32) - (end - deg)[ii]
    return ii, off


def steps(w):
    allcols = (1 << w) - 1
    rows = [((1 << b) - (1 << a)) for a in range(w) for b in range(a + 1, w + 1)]
    N = [x.bit_count() for x in range(1 << w)]
    A = [N[x & 0x555] for x in range(1 << w)]

    def adj(x):
        return (x << 1) | (x >> 1)

    def options(x, prev, used, closed, skip):
        for y in rows:
            if closed & y or (x and not x & y):
                continue
            f = closed | (x & ~y)
            if f & ((y & -y) - 1) and not f & 1:
                continue
            if f >> y.bit_length() and not f >> (w - 1):
                continue
            inter = x & (x << 1) & (x >> 1) & prev & y
            waste = N[x & (x << 1) & (x >> 1) & ~prev & ~y] + N[x & ~adj(x) & prev & y]
            if waste > skip:
                continue
            ta = y & ~x & adj(x)
            tb = x & ~y & adj(y)
            a = ta
            while True:
                b = tb
                while True:
                    g = skip - waste - N[ta ^ a] - N[tb ^ b]
                    r = b | (x & adj(a))
                    t = a | (y & adj(b))
                    q = N[a] + N[b]
                    if g >= 0 and N[r] == q and N[t] == q and not r & used:
                        q0 = A[b] + N[a] - A[a]
                        yield (
                            (y, x & y, t, f, g),
                            (
                                y,
                                a,
                                b,
                                N[y],
                                A[y],
                                q0,
                                q - q0,
                                N[inter] - A[inter],
                                A[inter],
                            ),
                        )
                    if not b:
                        break
                    b = (b - 1) & tb
                if not a:
                    break
                a = (a - 1) & ta

    states = [(0, 0, 0, 0, 3)]
    ids = {states[0]: 0}
    end = []
    arcs = []
    deg = []
    for s in states:
        x, prev, used, closed, sk = s
        end.append((x | closed) == allcols and N[x & (x << 1) & (x >> 1) & ~prev] <= sk)
        n = len(arcs)
        for key, e in options(*s):
            if key not in ids:
                ids[key] = len(states)
                states.append(key)
            arcs.append((ids[key],) + e)
        deg.append(len(arcs) - n)
    return (
        np.array(end, U),
        np.array(deg, np.int32),
        np.asarray(arcs, np.int32).T.copy(),
    )


def build(w, phases):
    assert len(phases) == 1
    height = 22 - w
    term, deg, edges = steps(w)
    log("steps", w, len(term), edges.shape[1])
    off = deg.cumsum(dtype=np.int32) - deg
    nz = np.flatnonzero(deg)
    start = off[nz]
    dest, y, a, b, dy, ev, qe, qo, ie, io = edges
    sym = y.astype(U) | (a.astype(U) << w) | (b.astype(U) << (2 * w))
    reach = np.zeros((height + 1, 10, len(deg)), U)
    reach[0, 0, :] = term
    cnt = qe + qo
    step = dy.astype(U)
    for r in range(1, height):
        for q in range(min(9, 2 * r) + 1):
            v = reach[r - 1, q - cnt, dest] << step
            v[q < cnt] = 0
            reach[r, q, nz] = np.bitwise_or.reduceat(v, start)
    log("bounds")

    def key(z, m, h, x, y, i, j):
        return (
            ((((np.asarray(z, dtype=np.int64) * 64 + m) * 32 + h) * 8 + x) * 8 + y) * 16
            + i
        ) * 16 + j

    current = np.array(
        [key(0, 55, 28 - p, 4 + p, 5 - p, 13 + p, 14 - p) for p in phases], np.int64
    )
    dag = []
    for level in range(height):
        z = (current >> 25).astype(np.int32)
        degree = deg[z]
        locs = degree.cumsum()
        cuts = np.unique(
            np.r_[0, locs.searchsorted(np.arange(180000, locs[-1], 180000)), len(z)]
        )
        ii = []
        jj = []
        ee = []
        for s, e in zip(cuts, cuts[1:]):
            f, k = expand(degree[s:e])
            f += int(s)
            t = off[z[f]] + k
            p = current[f].astype(np.int32)
            m = ((p >> 19) & 63) - dy[t]
            h = m - ((p >> 14) & 31) + ev[t]
            x = ((p >> 11) & 7) - qe[t]
            y = ((p >> 8) & 7) - qo[t]
            i = ((p >> 4) & 15) - ie[t]
            j = (p & 15) - io[t]
            a = dest[t]
            ok = np.flatnonzero(
                ((x | y | i | j | m | h | (m - h)) >= 0)
                & (np.abs(2 * h - m) < height - level)
                & (((reach[height - level - 1, x + y, a] >> m.astype(U)) & 1) != 0)
            )
            ii.append(f[ok])
            ee.append(t[ok])
            jj.append(key(a[ok], m[ok], h[ok], y[ok], x[ok], j[ok], i[ok]))
        del z, degree, locs
        if not jj or not any(len(a) for a in jj):
            return []
        zs = np.concatenate(jj)
        del jj
        perm = np.argsort(zs, kind="stable").astype(np.int32)
        zs = zs[perm]
        split = np.r_[True, zs[1:] != zs[:-1]]
        current = zs[split]
        child = np.empty(len(perm), np.int32)
        child[perm] = split.cumsum(dtype=np.int32) - 1
        del perm, split, zs
        dag.append((np.concatenate(ii), child, np.concatenate(ee), len(current)))
        log("layer", level, len(current), len(child))
        del ii, ee, child
    del reach, current
    result = []
    h = np.zeros(dag[-1][3], np.int32)
    p = np.ones(1, np.int64)
    while dag:
        src, dest, ee, _ = dag.pop()
        ok = h[dest] >= 0
        src = src[ok]
        ee = ee[ok]
        dest = h[dest[ok]]
        size = dag[-1][3] if dag else len(phases)
        degree = np.bincount(src, minlength=size).astype(np.int32)
        h = np.full(size, -1, np.int32)
        h[degree > 0] = np.arange((degree > 0).sum())
        dd = degree[degree > 0]
        if not dag:
            assert len(dd) == len(phases)
        start = dd.cumsum(dtype=np.int32) - dd
        p = np.add.reduceat(p[dest], start)
        result.append((start, dd, dest, sym[ee]))
        log("trim", len(dag), len(p), len(src), p.sum())
    log("sum", p)
    assert p.tolist() == [EXPECTED[w, phases[0]]]
    return result[::-1]


def generate(w, g, cut, phase):
    ht = len(g)
    stride = w
    assert (ht - 1) * stride + w <= 128
    allcols = (1 << w) - 1
    rev = np.array([int(f"{r:0{w}b}"[::-1], 2) for r in range(1 << w)], np.int32)
    lut = np.array(
        [
            [
                [
                    sum(
                        1 << ((y * stride + x) // 2)
                        for x in range(w)
                        if (x + y) % 2 == c and (r >> x) & 1
                    )
                    for r in range(1 << w)
                ]
                for c in range(2)
            ]
            for y in range(ht)
        ],
        U,
    )

    def append(prev, idx, y, j):
        a = j & allcols
        b = j >> w & allcols
        c = j >> (2 * w)
        return [prev[k][idx] | lut[y, k, a] for k in (0, 1)] + [
            prev[k + 2][idx] | lut[y - 1, k, b] | lut[y, k, c] for k in (0, 1)
        ]

    nbits = 25 if w == 11 else 2 * w
    tr = np.array(
        [
            [sum(((x >> j) & 1) << (5 * j + i) for j in range(5)) for x in range(32)]
            for i in range(5)
        ],
        np.int32,
    )

    def add(i, j):
        a, b = j & 31, rev[j] & 31
        return a << (5 * i), tr[i, a], b << (5 * i), tr[i, b]

    def best(t):
        return np.maximum(np.maximum(t[0], t[1]), np.maximum(t[2], t[3]))

    def halves(node, y1, y2, top):
        source = None
        z = np.zeros(len(node), dtype=U)
        data = [z] * 4
        for y in range(y1, y2):
            o, d, t, code = g[y]
            i, f = expand(d[node])
            pos = o[node[i]] + f
            if w != 11 and y1 == y == 0:
                v = (code[pos] & allcols).astype(np.int32)
                mask = v <= rev[v]
                pos = pos[mask]
                i = i[mask]
            node = t[pos]
            j = code[pos]
            data = append(data, i, y, j)
            r = (j & allcols).astype(np.int32)
            if w == 11:
                if top:
                    if y == 0:
                        corners = add(0, r)
                    elif y <= 4:
                        corners = [a[i] | b for a, b in zip(corners, add(y, r))]
                    if y == 4:
                        keep = np.flatnonzero(corners[0] == best(corners))
                        score = -corners[0][keep]
                        data = [a[keep] for a in data]
                        node = node[keep]
                        del corners
                    if y > 4:
                        score = score[i]
                else:
                    if y == y1:
                        corners = add(10 - y, r)
                        source = i
                    else:
                        corners = [a[i] | b for a, b in zip(corners, add(10 - y, r))]
                        source = source[i]
                    if y == 10:
                        score = -best(corners)
            elif top:
                if y == y1:
                    score = r
                elif y == y1 + 1:
                    score = (score[i] << w) + r
                    reflected = (rev[score >> w] << w) + rev[r]
                    keep = np.flatnonzero(score <= reflected)
                    data = [a[keep] for a in data]
                    node = node[keep]
                    score = score[keep]
                else:
                    score = score[i]
            else:
                if y == y2 - 2:
                    score = r
                if y == y2 - 1:
                    score = np.minimum(
                        (r << w) + score[i], (rev[r] << w) + rev[score[i]]
                    )
                source = i if y == y1 else source[i]
        return node if top else source, score, data

    counts = np.ones(1, dtype=np.int64)
    for o, d, t, code in g[cut:][::-1]:
        counts = np.add.reduceat(counts[t], o)
    for p in (phase,):
        ix, top, hs = halves(np.array([0], np.int32), 0, cut, True)
        order = np.argsort(ix, kind="stable")
        ix = ix[order]
        top = top[order]
        for index in range(4):
            hs[index] = hs[index][order]
        del order
        starts = np.flatnonzero(np.r_[True, ix[1:] != ix[:-1]])
        base = ix[starts]
        log("prefix", p, len(ix), len(base))
        off = counts[base].cumsum()
        cuts = np.unique(
            np.r_[0, off.searchsorted(np.arange(250000, off[-1], 250000)), len(base)]
        )
        for low, up in zip(cuts, cuts[1:]):
            sel = base[low:up]
            nodes, bottom, bs = halves(sel, cut, ht, False)
            keys = (nodes.astype(np.int64) << nbits) - bottom
            j = np.argsort(keys, kind="stable")
            keys = keys[j]
            bs = [v[j] for v in bs]
            begin = np.r_[0, counts[sel].cumsum()[:-1]].astype(np.int32)
            s = int(starts[low])
            end = int(starts[up]) if up < len(base) else len(ix)
            uu = np.repeat(
                np.arange(up - low, dtype=np.int32), np.diff(np.r_[starts[low:up], end])
            )
            pos = begin[uu]
            size = (
                np.searchsorted(
                    keys, (uu.astype(np.int64) << nbits) - top[s:end], side="right"
                ).astype(np.int32)
                - pos
            )
            cs = size.cumsum()
            jumps = np.unique(
                np.r_[0, cs.searchsorted(np.arange(16384, cs[-1], 16384)), len(size)]
            )
            for lo, r in zip(jumps, jumps[1:]):
                if cs[r - 1] == (cs[lo - 1] if lo else 0):
                    continue
                a, f = expand(size[lo:r])
                i = a + int(lo)
                k = f + pos[i]
                h = [v[k] | u[i + s] for u, v in zip(hs, bs)]
                yield p, [h[p], h[1 - p], h[2 + p], h[3 - p]]
        del ix, top, hs, starts, base


WALK48 = (
    "UUUUURURDDLDRRUUUURDDRRULUURRDRRURDDRDLLULLDRDRRDLLDDLULLURRULLLD"
    "DLDRRDDRRURRUURDDDRURULURRURULLDLU"
)

SEQ = "PPPPPPHPHHPPPPPHHHPHHHHHPHHPPPPHHPPHHPHHHHHPHHHHHHHHHHPHHPHHHHHHHPPPPPPPPPPPHHHHHHHPPHPHHHPPPPPPHPHH"
Q = [i for i in range(1, 99) if SEQ[i - 1 : i + 2] == "HPH"]
H = [i for i in range(100) if SEQ[i] == "H"]
M = sorted(Q + H)
# Per parity, group H indices by exposure to neither P type, ordinary P,
# singleton P or both. Index 99 has no successor.
GG = [
    [
        [
            i
            for i in H
            if i % 2 == c
            and (
                2 * bool(i - 1 in Q or i + 1 in Q)
                + int(any(0 <= j < 100 and j not in M for j in (i - 1, i + 1)))
            )
            == k
        ]
        for k in range(4)
    ]
    for c in range(2)
]


def setup(w, h):
    global S, L, R
    S = w
    assert (h - 1) * S + w <= 128
    L = S // 2
    R = L + (w % 2)


def dirs(v, c):
    if S == 10:
        a = v & odd[c]
        b = v & even[c]
        return a | ((v & lm[c]) >> 1), b | ((v & rm[c]) << 1), v >> 5, v << 5
    if tight:
        if c:
            return v & leftmask[c], (v & rightmask[c]) << 1, v >> L, v << R
        return (v & leftmask[c]) >> 1, v & rightmask[c], v >> R, v << L
    if c:
        return v, v << 1, v >> L, v << R
    return v >> 1, v, v >> R, v << L


def nb(v, c):
    if S == 10:
        return v | ((v & lm[c]) >> 1) | ((v & rm[c]) << 1) | (v >> 5) | (v << 5)
    if c:
        return (v & leftmask[c]) | ((v & rightmask[c]) << 1) | (v >> L) | (v << R)
    return ((v & leftmask[c]) >> 1) | (v & rightmask[c]) | (v >> R) | (v << L)


def deg(v, c):
    a, b, d, e = dirs(v, c)
    return a & b & (d | e) | d & e & (a | b), a & b & d & e


def two(v, c):
    a, b, d, e = dirs(v, c)
    return a & b | d & e | (a | b) & (d | e)


def both(x, y, c):
    return nb(x, c) & nb(y, c) & two(x | y, c)


def union(xs):
    r = U(0)
    for z in xs:
        r = r | z
    return r


def prep(p, pack):
    h = pack[:2]
    qs = pack[2:]
    a = []
    b = []
    d = []
    e = []
    for c in (0, 1):
        k = 1 ^ p ^ c
        tri, full = deg(h[1 - c], k)
        i = h[c] & full
        n = h[c] & nb(qs[1 - c], k)
        free = h[c] & ~(i | n)
        a.append(i | np.where(pc(i) < len(GG[c][0]), free, U(0)))
        b.append(free)
        d.append(n)
        e.append(n & ~tri)
    return a, b, d, e


def halo(w, h):
    return [
        [
            U(
                sum(
                    1 << z
                    for z in {
                        (x + S * y) // 2 % 64
                        for x in range(-r, w + r)
                        for y in range(-r, h + r)
                        if (x + y) % 2 == k and (x < 0 or x >= w or y < 0 or y >= h)
                    }
                )
            )
            for k in range(2)
        ]
        for r in range(14)
    ]


def sweep(D, p, start, end, ok):
    # Track four possible directions of arrival modulo 128. Each next
    # direction has three eligible predecessors, excluding its inverse.
    step = 1 if end > start else -1
    a = b = d = e = D[start]
    for i in range(start + step, end + step, step):
        k = (i & 1) ^ p ^ 1
        v = D[i]
        if i in M and i - step in M:
            a, b, d, e = turn(a, b, d, e, k)
            a, b, d, e = a & v, b & v, d & v, e & v
            D[i] = a | b | d | e
            continue
        left = a | d | e
        r = b | d | e
        u = a | b | d
        t = a | b | e
        if S == 10:
            a = (left | (left >> 1) | (left << 63)) & v
            b = (r | (r << 1) | (r >> 63)) & v
            d = ((u >> 5) | (u << 59)) & v
            e = ((t << 5) | (t >> 59)) & v
        elif k:
            a = left & v
            b = ((r << 1) | (r >> 63)) & v
            d = ((u >> L) | (u << (64 - L))) & v
            e = ((t << R) | (t >> (64 - R))) & v
        else:
            a = ((left >> 1) | (left << 63)) & v
            b = r & v
            d = ((u >> R) | (u << (64 - R))) & v
            e = ((t << L) | (t >> (64 - L))) & v
        D[i] = a | b | d | e
    ok &= D[end] != 0


def take(D, k):
    return [None] * 5 + [z[k] for z in D[5:]]


def check(D, p, ids, ok):
    # Within each group the number of required sites equals the number
    # of labels. A site covered by a single domain forces that label.
    for z in ids:
        seen = rep = pin = U(0)
        for i in z:
            x = D[i]
            one = np.where(x & (x - U(1)) == 0, x, U(0))
            ok &= (pin & one) == 0
            pin = pin | one
            rep = rep | seen & x
            seen = seen | x
        ok &= pc(seen) == len(z)
        for i in z:
            x = D[i]
            must = x & ~rep
            ok &= (must & (must - U(1))) == 0
            D[i] = np.where(
                must != 0, must, np.where((x & (x - U(1))) == 0, x, x & ~pin)
            )


def blocks(t):
    return [
        [i for i in group if i in t and i % 2 == c]
        for group in [Q, H]
        for c in range(2)
    ]


stat = np.zeros(80, np.int64)


def solve(D, p, ids, depth=0):
    stat[8 + depth] += len(D[6])
    for r in range(3 if not depth else 2):
        ok = np.ones(len(D[6]), bool)
        sweep(D, p, 5, 99, ok)
        if not depth and not r:
            for z in ids:
                ok &= pc(union(D[i] for i in z)) == len(z)
            k = np.flatnonzero(ok)
            stat[1] += len(k)
            if not len(k):
                return
            D = take(D, k)
            ok = ok[k]
        sweep(D, p, 99, 5, ok)
        check(D, p, ids, ok)
        k = np.flatnonzero(ok)
        if not depth:
            stat[2 + r] += len(k)
        if not len(k):
            return
        D = take(D, k)
    ix = sum(ids, [])
    Z = np.stack([D[i] for i in ix])
    size = pc(Z)
    size[size == 1] = 128
    pick = size.argmin(axis=0)
    ii = np.arange(len(D[6]))
    f = size[pick, ii]
    done = np.flatnonzero(f == 128)
    if len(done):
        for jj in done:
            exact_finish({i: int(D[i][jj]) for i in ix}, p)
        f[done] = 0
    assert depth <= 1
    rows, k = expand(f.astype(np.int32))
    B = take(D, rows)
    A = Z[:, rows]
    best = Z[pick, ii]
    best[done] = 0
    start = f.cumsum(dtype=np.int32) - f
    for z in range(int(f.max())):
        idx = np.flatnonzero(f > z)
        bit = best[idx] & -best[idx]
        A[pick[idx], start[idx] + z] = bit
        best[idx] ^= bit
    assert not best.any()
    for i, x in zip(ix, A):
        B[i] = x
    for j in range(0, len(rows), 8192):
        collect(take(B, slice(j, j + 8192)), p, 1)


STEP = {"U": 1j, "D": -1j, "R": 1, "L": -1}


def dist(z):
    return abs(z.real) + abs(z.imag)


def exact_finish(assignment, phase):
    """Only needed if a complete assignment survives the relaxation."""
    stat[5] += 1
    fixed = {}
    for i, bit in assignment.items():
        assert bit.bit_count() == 1
        y, x = divmod(2 * (bit.bit_length() - 1) + (phase ^ (i & 1)), S)
        if S == 10:
            y, x = divmod(bit.bit_length() - 1, 5)
            x = 2 * x + ((phase ^ i ^ y) & 1)
        fixed[i] = x + 1j * y
    used = set(fixed.values())
    assert len(used) == len(fixed)
    keys = sorted(fixed)
    gaps = []
    for a, b in zip(keys, keys[1:]):
        if dist(fixed[a] - fixed[b]) > b - a:
            return
        if b > a + 1:
            gaps.append((a, b, 1))
    gaps.sort(key=lambda g: g[1] - g[0])
    if keys[-1] < 99:
        gaps.append((keys[-1], 100, 1))
    if keys[0] > 0:
        gaps.append((keys[0], -1, -1))
    order = [(i, stop, d) for a, stop, d in gaps for i in range(a + d, stop, d)]
    assert keys == M

    def visit(k):
        if k == len(order):
            raise AssertionError(("unresolved full walk", fixed))
        i, b, d = order[k]
        for offset in STEP.values():
            z = fixed[i - d] + offset
            if z in used:
                continue
            if 0 <= b < 100 and dist(z - fixed[b]) > abs(b - i):
                continue
            fixed[i] = z
            used.add(z)
            visit(k + 1)
            used.remove(z)

    visit(0)


def init(w, h):
    global edge, box, hm, ids, leftmask, rightmask, tight
    setup(w, h)

    def mask(f):
        return [
            U(
                sum(
                    1 << ((x + S * y) // 2)
                    for x in range(w)
                    for y in range(h)
                    if (x + y) % 2 == c and f(x, y)
                )
            )
            for c in range(2)
        ]

    global odd, even, lm, rm
    odd = mask(lambda x, y: x % 2 == 1)
    even = mask(lambda x, y: x % 2 == 0)
    lm = mask(lambda x, y: x % 2 == 0 and x > 0)
    rm = mask(lambda x, y: x % 2 == 1 and x < w - 1)
    tight = w == S
    leftmask = mask(lambda x, y: x > 0)
    rightmask = mask(lambda x, y: x < w - 1)
    edge = mask(lambda x, y: x in (0, w - 1) or y in (0, h - 1))
    box = mask(lambda x, y: True)
    hm = halo(w, h)
    ids = blocks(set(M))


def turn(a, b, d, e, c):
    left = a | d | e
    r = b | d | e
    if S == 10:
        return (
            (left & odd[c]) | ((left & lm[c]) >> 1),
            (r & even[c]) | ((r & rm[c]) << 1),
            (a | b | d) >> 5,
            (a | b | e) << 5,
        )
    if tight:
        left &= leftmask[c]
        r &= rightmask[c]
    if c:
        return left, r << 1, (a | b | d) >> L, (a | b | e) << R
    return left >> 1, r, (a | b | d) >> R, (a | b | e) << L


def three(z, p, v, w):
    a, b, d, e = dirs(z, p)
    a, b, d, e = turn(a & v, b & v, d & v, e & v, 1 - p)
    a, b, d, e = turn(a & w, b & w, d & w, e & w, p)
    return a | b | d | e


def bridge(z, p, v, w):
    return three(z, p, v, w) | (nb(z & edge[p], p) & edge[1 - p])


def initial(p, pack, roles=None):
    q = 1 - p
    he, ho, x, y = pack
    (ue, uo), (re, ro), (ne, no), (xe, xo) = roles or prep(p, pack)
    stat[66] += len(he)
    # The two R-U-N triples must involve different Q sites. R and N are disjoint.
    nr0 = nb(ro, q)
    m = ue & nr0 & nb(no, q)
    near = nb(m, p)
    nr = no & near
    arm = x & nb(nr, q)
    v = (pc(m) >= 2) & (pc(ro & near) >= 2) & (pc(arm) >= 2) & ((arm & nb(xo, q)) != 0)
    k = np.flatnonzero(v)
    stat[67] += len(k)
    if not len(k):
        return None
    he, ho, x, y, ue, uo, re, ro, ne, no, xe, xo, nr, nr0, m = (
        z[k] for z in (he, ho, x, y, ue, uo, re, ro, ne, no, xe, xo, nr, nr0, m)
    )
    long_o = uo & nb(ue & two(uo, q), p)
    long_e = ue & nb(uo & two(ue, p), q)
    le3 = ne & nb(long_o, q)
    lo3 = no & nb(long_e, p)
    le = ne & nb(uo, q)
    e = box[p] & ~(he | x)
    o = box[q] & ~(ho | y)
    # simultaneous length-three bridges
    r32 = re & nr0
    r82 = re & nb(long_o, q)
    # adjacent endpoints require two possible R neighbours for R32
    a0 = nb(r32, p) & o
    bend = nb((nb(a0 & two(he | x, p), q) | nb(a0, q) & two(ho | y, q)) & e, p)
    r35 = ro & (nb(re & two(ro, q), p) | bend)
    h85 = xo & bridge(r82, p, o, e)
    n36 = ne & nb(r35, q)
    a = ne & nr0
    b = no & nb(re, p)
    z18 = x & nb(lo3, q) & nb(nr, q)
    z24 = x & nb(lo3, q) & nb(b, q)
    z86 = x & both(h85, nr, q)
    z54 = x & nb(lo3, q) & nb(no & nb(ne, p), q)
    z7 = y & both(xe, a, p)
    z37 = y & nb(le3, p) & nb(n36, p)
    z43 = y & two(le3, p)
    z57 = y & nb(le3, p) & nb(ne & nb(no, q), p)
    z97 = y & both(xe, le, p)
    ok = (
        (z18 != 0)
        & (z24 != 0)
        & (z86 != 0)
        & (z54 != 0)
        & (z7 != 0)
        & (z37 != 0)
        & (z43 != 0)
        & (z57 != 0)
        & (z97 != 0)
    )
    ok &= (pc(le3) >= 4) & (pc(lo3) >= 3) & (pc(r82) >= 3) & (pc(le) >= 5)
    ok &= ((z18 | z24 | z86 | z54) == x) & ((z7 | z37 | z43 | z57 | z97) == y)
    ok &= (no & nb(z54, p) & nb(ne & nb(z57, q), p)) != 0
    stat[68] += int(ok.sum())
    kk = np.flatnonzero(ok)

    def opposite(z, n, v, c):
        return nb(z, 1 - c) & n & (~v | nb(z & two(v, c), 1 - c))

    def path3(v, u1, u2, c):
        a, b, d, e = dirs(nb(v, c) & u1, 1 - c)
        a, b, d, e = turn(a & u2, b & u2, d & u2, e & u2, c)
        return nb((a | b | d | e) & u1, 1 - c)

    (
        he,
        ho,
        x,
        y,
        ue,
        uo,
        re,
        ro,
        ne,
        no,
        xe,
        xo,
        le,
        le3,
        lo3,
        long_o,
        z7,
        z18,
        z24,
        z37,
        z43,
        z54,
        z57,
        z86,
        z97,
        nr,
        b,
        n36,
        h85,
        r35,
        r32,
        r82,
        a,
        m,
    ) = (
        z[kk]
        for z in (
            he,
            ho,
            x,
            y,
            ue,
            uo,
            re,
            ro,
            ne,
            no,
            xe,
            xo,
            le,
            le3,
            lo3,
            long_o,
            z7,
            z18,
            z24,
            z37,
            z43,
            z54,
            z57,
            z86,
            z97,
            nr,
            b,
            n36,
            h85,
            r35,
            r32,
            r82,
            a,
            m,
        )
    )
    n19 = opposite(z18, no, nr, q) & lo3
    n23 = opposite(z24, no, b, q) & lo3
    n38 = opposite(z37, ne, n36, p) & le3
    n42 = nb(z43, q) & le3
    n23 &= path3(n19, ue, uo, q)
    n42 &= path3(n38, uo, ue, p)
    z24 &= nb(n23, q)
    z43 &= nb(n42, p)
    n55 = no & opposite(z54, no, lo3, q)
    n56 = ne & opposite(z57, ne, le3, p)
    n56 &= nb(n55, q)
    n55 &= nb(n56, p)
    z54 &= nb(n55, q)
    z57 &= nb(n56, p)

    def diff(x, y):
        return x & ~np.where((y & (y - U(1))) == 0, y, U(0))

    z37 = diff(z37, z43)
    z18 = diff(z18, z24)
    z86 = diff(z86, z24)
    z86 = diff(z86, z54)
    z7 = diff(z7, z97)
    z97 = diff(z97, z7)
    ok = (
        (z18 != 0)
        & (z24 != 0)
        & (z37 != 0)
        & (z43 != 0)
        & (z86 != 0)
        & (z7 != 0)
        & (z57 != 0)
        & (z97 != 0)
        & (z54 != 0)
    )
    ok &= ((z18 | z24 | z54 | z86) == x) & ((z7 | z37 | z43 | z57 | z97) == y)
    ok &= (
        (pc(z18 | z86) >= 2)
        & (pc(z24 | z54) >= 2)
        & (pc(z43 | z57) >= 2)
        & (pc(z37 | z43 | z57) >= 3)
    )
    n8 = opposite(z7, ne, xe, p) & a
    n17 = opposite(z18, no, n19, q) & nr
    n87 = opposite(z86, no, h85, q) & nr
    n25 = opposite(z24, no, n23, q) & b
    n36 = opposite(z37, ne, n38, p) & n36
    m16 = m & nb(n17, q)
    m88 = m & nb(n87, q)
    r9 = ro & nb(n8, p)
    r15 = ro & nb(m16, p)
    r89 = ro & nb(m88, p)
    r35 = r35 & nb(n36, p)
    r31 = ro & nb(r32, p)
    r26 = re & nb(n25, q)
    ok &= (pc(m16 | m88) >= 2) & (pc(r9 | r15 | r89 | r35 | r31) >= 5)
    ok &= (
        (pc(r15 | r89) >= 2)
        & (pc(r31 | r35) >= 2)
        & (pc(r9 | r15 | r89) >= 3)
        & (pc(r9 | r31 | r35) >= 3)
    )
    ok &= (pc(r32 | r26 | r82) >= 5) & (pc(r32 | r26) >= 2)
    kept = np.flatnonzero(ok)
    stat[69] += len(kept)
    he, ho, x, y, re, ro, xe, xo, z97, z86, r9, r15, r89, r35, r26, r32, r82 = (
        z[kept]
        for z in (
            he,
            ho,
            x,
            y,
            re,
            ro,
            xe,
            xo,
            z97,
            z86,
            r9,
            r15,
            r89,
            r35,
            r26,
            r32,
            r82,
        )
    )
    e = box[p] & ~(he | x)
    o = box[q] & ~(ho | y)
    r32 &= bridge(r35, q, e, o)
    # Adjacent R31 and R35 are required to be distinct on a straight bridge.
    side = nb(r35, q) & e
    bend = nb((nb(side & two(ho | y, q), p) | nb(side, p) & two(he | x, p)) & o, q)
    r32 &= two(ro, q) | bend
    r31 = ro & nb(r32, p)
    x85 = xo & nb(z86, p)
    h82 = r82 & bridge(x85, q, e, o)
    x96 = xe & nb(z97, q)

    def pp(a, c, N):
        b = U(0)
        for _ in range(N):
            t = c ^ 1
            a, b = (
                (nb(a, c) | b) & (e if t == p else o),
                (a & edge[c]) | (nb(b, t) & edge[c]),
            )
            c = t
        return nb(a, c) | b

    # R9 -> R15, R26 -> R31, R89 -> X96
    r15 &= pp(r9, q, 5)
    r31 &= pp(r26, p, 4)
    x96 &= pp(r89, q, 6)
    ok = (x96 != 0) & (r31 != 0) & (r15 != 0) & (h82 != 0)
    ok &= (
        (pc(r9 | r15 | r89 | r35 | r31) >= 5)
        & (pc(r32 | h82 | r26) >= 3)
        & (pc(r32 | h82) >= 2)
    )
    ok &= (
        (pc(r15 | r89) >= 2)
        & (pc(r31 | r35) >= 2)
        & (pc(r9 | r15 | r89) >= 3)
        & (pc(r9 | r31 | r35) >= 3)
    )
    sel = np.flatnonzero(ok)
    stat[70] += len(sel)
    if roles is not None:
        assert k[kk[kept[sel]]].tolist() == [0]
    # Apply the selections to the matching groups of narrowed domains.
    weak = (
        n8,
        m16,
        n17,
        n19,
        n23,
        n25,
        n36,
        n38,
        n42,
        n55,
        n56,
        n87,
        m88,
        z7,
        z18,
        z24,
        z37,
        z43,
        z54,
        z57,
    )
    strong = (r9, r15, r26, r31, r32, r35, h82, x85, z86, r89, x96, z97)
    return (
        [a[sel] for a in (he, ho, x, y)]
        + [a[kept[sel]] for a in weak]
        + [a[sel] for a in strong]
    )


def fast(D, p):
    ok = np.ones(len(D[6]), bool)
    for t in (M, M[::-1]):
        for a, b in zip(t, t[1:]):
            c = p ^ (a & 1)
            if abs(a - b) == 1:
                if a in Q:
                    x = D[2 * a - b]
                    D[b] = D[b] & nb(D[a], c) & (~x | nb(D[a] & two(x, 1 - c), c))
                else:
                    D[b] = D[b] & nb(D[a], c)
            else:
                v = D[a]
                for i in range(a + 1 if b > a else a - 1, b, 1 if b > a else -1):
                    v = D[i] & pnb(v, c)
                    c = 1 - c
                D[b] = D[b] & pnb(v, c)
        ok &= D[t[-1]] != 0
        for z in ids:
            ok &= pc(union(D[i] for i in z)) == len(z)
        for z in ids[:2]:
            seen = U(0)
            for i in z:
                x = D[i]
                one = np.where(x & (x - U(1)) == 0, x, U(0))
                ok &= (seen & one) == 0
                seen = seen | one
            for i in z:
                x = D[i]
                D[i] = np.where((x & (x - U(1))) == 0, x, x & ~seen)
        k = np.flatnonzero(ok)
        stat[71 + (t[0] != 6)] += len(k)
        if not len(k):
            return False
        D[:] = take(D, k)
        ok = ok[k]
    return True


def pnb(v, c):
    if S == 10:
        return (
            v
            | (v >> 1)
            | (v << 1)
            | (v << 63)
            | (v >> 63)
            | (v >> 5)
            | (v << 59)
            | (v << 5)
            | (v >> 59)
        )
    if c:
        return (
            v
            | (v << 1)
            | (v >> 63)
            | (v >> L)
            | (v << (64 - L))
            | (v << R)
            | (v >> (64 - R))
        )
    return (
        v
        | (v >> 1)
        | (v << 63)
        | (v >> R)
        | (v << (64 - R))
        | (v << L)
        | (v >> (64 - L))
    )


def starting(p, data, roles=None):
    pack = data[:4]
    D = [None] * 100
    roles = roles or prep(p, pack)
    for c in (0, 1):
        for r, group in enumerate(GG[c]):
            for i in group:
                D[i] = roles[r][c]
        for i in Q:
            if i % 2 == c:
                D[i] = pack[c + 2]
    for i in range(5, 100):
        if i not in M:
            c = i & 1
            r = min(abs(i - j) for j in M)
            D[i] = ~(pack[c] | pack[c + 2]) | hm[r][c ^ p]
    for i, v in zip(
        (
            8,
            16,
            17,
            19,
            23,
            25,
            36,
            38,
            42,
            55,
            56,
            87,
            88,
            7,
            18,
            24,
            37,
            43,
            54,
            57,
            9,
            15,
            26,
            31,
            32,
            35,
            82,
            85,
            86,
            89,
            96,
            97,
        ),
        data[4:],
        strict=True,
    ):
        D[i] = v
    return D


def main_solve(p, data):
    D = starting(p, data)
    if fast(D, p):
        collect(D, p, 0)


pending = [[], []]
length = [0, 0]


def collect(D, p, branch):
    if D is not None:
        pending[branch].append(D[5:])
        length[branch] += len(D[6])
    if length[branch] and (D is None or length[branch] >= 7000):
        group = [None] * 5 + [np.concatenate(a) for a in zip(*pending[branch])]
        pending[branch].clear()
        length[branch] = 0
        for i in range(0, len(group[6]), 8192):
            solve(take(group, slice(i, i + 8192)), p, ids, branch)


def check_all(w, g, cut, root):
    init(w, 22 - w)
    phase = 0
    buf = []
    n = 0

    def flush():
        nonlocal n
        if n:
            data = [np.concatenate(a) for a in zip(*buf)]
            for i in range(0, n, 8192):
                main_solve(phase, [z[i : i + 8192] for z in data])
            buf.clear()
            n = 0

    def finish():
        flush()
        collect(None, phase, 0)
        while length[1]:
            collect(None, phase, 1)

    for r, (p, pack) in enumerate(generate(w, g, cut, root)):
        if phase != p:
            finish()
            phase = p
        k = initial(p, pack)
        if k and len(k[0]):
            buf.append(k)
            n += len(k[0])
            if n >= 15000:
                flush()
        if r % (4000) == 0:
            log(r, stat[66:73].tolist(), stat[:10].tolist())
    finish()
    assert not any(length) and not any(pending) and stat[8] == stat[72]
    log("done", w, root, stat[66:73].tolist(), stat[:10].tolist())


def controls():
    assert len(SEQ) == 100 and len(H) == 55 and len(Q) == 9 and len(M) == 64
    assert all(i + 2 not in Q for i in Q)
    assert [sum(i % 2 == c for i in H) for c in range(2)] == [28, 27]
    assert [sum(i % 2 == c for i in Q) for c in range(2)] == [4, 5]
    assert [len(g[0]) for g in GG] == [13, 14]
    assert sum(i + 1 in H for i in H) == 39
    assert len(WALK48) == 99
    z = [0j]
    for m in WALK48:
        z.append(z[-1] + STEP[m])
    assert len(set(z)) == 100
    assert sum(dist(z[i] - z[j]) == 1 for i in H for j in H if j > i + 1) == 48
    tried = 0
    for reflection in (False, True):
        for turn in range(4):
            a = [(v.conjugate() if reflection else v) * 1j**turn for v in z]
            corner = min(a[i].real for i in M) + 1j * min(a[i].imag for i in M)
            a = [v - corner for v in a]
            w = 1 + int(max(a[i].real for i in M))
            h = 1 + int(max(a[i].imag for i in M))
            if w > 10 or h > 12:
                continue
            w, h = 10, 12
            init(w, h)
            p = int(a[0].real + a[0].imag) % 2
            vals = [int(v.real + S * v.imag) % 128 for v in a]

            def bits(group):
                return np.array([sum(1 << (vals[i] // 2) for i in group)], U)

            pack = [
                bits([i for i in group if i % 2 == c])
                for group in (H, Q)
                for c in (0, 1)
            ]
            roles = [
                [bits(GG[c][r] + (GG[c][3] if r == 2 else [])) for c in (0, 1)]
                for r in range(4)
            ]
            data = initial(p, pack, roles)
            D = starting(p, data, roles)
            assert fast(D, p)
            assert all(D[i][0] & bits([i])[0] for i in range(5, 100))
            D = [bits([i]) for i in range(100)]
            ok = np.ones(1, bool)
            sweep(D, p, 5, 99, ok)
            sweep(D, p, 99, 5, ok)
            check(D, p, ids, ok)
            assert ok.all() and all(x[0] for x in D)
            tried += 1
    assert tried >= 4
    stat.fill(0)
    log("48-contact walk control", tried)


EXPECTED = {
    (10, 0): 3179703218,
    (10, 1): 3179703218,
    (11, 0): 4095354328,
    (11, 1): 4123084484,
}
CASES = {str(w) + "ab"[p]: (w, p) for w, p in EXPECTED}


def certify(names):
    controls()
    for name in names:
        w, p = CASES[name]
        stat.fill(0)
        log("case", name)
        g = build(w, (p,))
        assert len(g) == 22 - w
        check_all(w, g, 6, p)
        del g
        gc.collect()
        log("complete", name)
    print("PASS only for connected H in the named S100a cases", *names)


if __name__ == "__main__":
    certify(sys.argv[1:] or list(CASES))
```

### audit.py

```python
"""Development checks for verify_wide.py. Independent tiny geometry and path tests."""

from collections import Counter
from itertools import product
import verify_wide as v
import numpy as np


def adjacent(z):
    x, y = z
    return {(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)}


def brute(w, h):
    board = set(product(range(w), range(h)))
    nconv = 0
    counted = Counter()

    def interval(xs):
        return xs and max(xs) - min(xs) == len(xs) - 1

    for z in range(1, 1 << (w * h)):
        s = {a for a in board if (z >> (w * a[1] + a[0])) & 1}
        if not all(interval([x for x, t in s if t == y]) for y in range(h)):
            continue
        if not all(interval([y for t, y in s if t == x]) for x in range(w)):
            continue
        group = {next(iter(s))}
        while True:
            more = group | set.union(*(adjacent(a) & s for a in group))
            if more == group:
                break
            group = more
        if group != s:
            continue
        nconv += 1
        x = {u: adjacent(u) & s for u in board - s if len(adjacent(u) & s) >= 2}
        i = {u for u in s if adjacent(u) <= s}
        thin = sum(
            1
            for u in s
            if len(adjacent(u) & s) == 2
            and len(set(a for a, b in adjacent(u) & s))
            * len(set(b for a, b in adjacent(u) & s))
            == 2
        )
        assert len(i) == len(s) - 2 * (w + h) + 4 + len(x) + thin

        candidates = list(x)
        for sel in range(1 << len(x)):
            qs = {u for b, u in enumerate(candidates) if (sel >> b) & 1}
            if len(x) - len(qs) + thin > 3:
                continue
            if len(set().union(*(x[a] for a in qs))) != 2 * len(qs):
                continue
            counted[
                (
                    frozenset(s),
                    frozenset(qs),
                    sum((a + b) % 2 == 0 for a, b in i),
                    sum((a + b) % 2 == 1 for a, b in i),
                )
            ] += 1
    return nconv, counted


def from_steps(w, h):
    ends, n, arcs = v.steps(w)
    off = n.cumsum() - n
    got = Counter()

    def walk(y, src, s, qs, i, j):
        if y == h:
            if ends[src]:
                got[(s, qs, i, j)] += 1
            return

        def cells(r, t):
            return frozenset((x, t) for x in range(w) if r >> x & 1)

        for a in range(off[src], off[src] + n[src]):
            dest, row, q0, q1, area, even, x, z, ii, jj = map(int, arcs[:, a])
            assert area == len(cells(row, y)) and even == len(cells(row & 0x555, y))
            marks = cells(q0, y - 1) | cells(q1, y)
            assert (
                x == sum((u + t) % 2 == y % 2 for u, t in marks) and len(marks) == x + z
            )
            if y % 2:
                ii, jj = jj, ii
            walk(y + 1, dest, s | cells(row, y), qs | marks, i + ii, j + jj)

    walk(0, 0, frozenset(), frozenset(), 0, 0)
    return got


def bend_check():
    # Directly enumerate every such path around each small K.
    shapes = from_steps(4, 4)
    cores = {e[0] for e in shapes}
    n = 0
    for s in cores:
        for a in s:
            for u in adjacent(a) - s:
                for t in adjacent(u) - s:
                    for b in (adjacent(t) & s) - adjacent(a):
                        assert len(adjacent(u) & s) >= 2 or len(adjacent(t) & s) >= 2
                        n += 1
    return n


def steps_on_plane(w):
    h = 22 - w
    v.init(w, h)

    def bit(t):
        x, y = t
        return 1 << (((x + w * y) // 2) % 64)

    def inside(t):
        return 0 <= t[0] < w and 0 <= t[1] < h

    n = 0
    for t in product(range(w), range(h)):
        x, y = t
        c = sum(t) % 2
        z = np.array([bit(t)], v.U)
        actual = v.dirs(z, c)
        assert len(actual) == 4
        for x1, y1 in product(range(-1, 2), repeat=2):
            if abs(x1) + abs(y1) != 1:
                continue
            a = (x + x1, y + y1)
            k = [(-1, 0), (1, 0), (0, -1), (0, 1)].index((x1, y1))
            assert int(actual[k][0]) & int(v.box[1 - c]) == (bit(a) if inside(a) else 0)
            n += 1
        assert int(v.nb(z, c)[0]) & int(v.box[1 - c]) == sum(
            bit(a) for a in adjacent(t) if inside(a)
        )
    # Test every length-six sequence of nonreversing steps from two locations.
    paths = [[(0, 0)]]
    for _ in range(6):
        paths = [r + [z] for r in paths for z in adjacent(r[-1]) - set(r[-2:])]
    npaths = 0
    for x, y in ((0, 0), (w - 1, h - 1), (w // 2, h // 2), (0, h - 1)):
        for start in (5, 15):
            pp = [[(a + x, b + y) for a, b in r] for r in paths]
            # Marked sites, unlike P, must stay inside.
            pp = [
                r
                for r in pp
                if all(inside(z) for i, z in enumerate(r, start) if i in v.M)
            ]
            D = [None] * start + [
                np.array([bit(r[i]) for r in pp], v.U) for i in range(7)
            ]
            ok = np.ones(len(pp), bool)
            ph = (x + y + start) % 2
            v.sweep(D, ph, start, start + 6, ok)
            v.sweep(D, ph, start + 6, start, ok)
            assert ok.all()
            npaths += len(pp)
    return n, npaths


def join_check(w, p):
    # Compare joined multisets with an uncut traversal, scoring the actual
    # transformed matrices. Synthetic row codes test the join independently
    # of the connected shapes. Two states per layer and repeated row masks
    # create both shared suffixes and ties.
    from random import Random
    from contextlib import redirect_stdout
    from io import StringIO

    rng = Random(91 + w)
    h = 22 - w
    arcs = []
    graph = []
    for i in range(h):
        rows = []
        dest = []
        codes = []
        counts = []
        for k in range(1 if i == 0 else 2):
            row = []
            for r in range(3 if i in (0, h - 1, 6) else 2):
                a, b = sorted(rng.sample(range(w + 1), 2))
                mask = (1 << b) - (1 << a)
                if i == 0 and r == 0:
                    mask = (1 << w) - 1
                up = 1 << rng.randrange(w) if i and r % 2 else 0
                down = 1 << rng.randrange(w) if i else 0
                child = (k + r) % 2 if i < h - 1 else 0
                row.append((child, mask, up, down))
                dest.append(child)
                codes.append(mask | (up << w) | (down << (2 * w)))
            counts.append(len(row))
            rows.append(row)
        arcs.append(rows)
        d = np.array(counts, np.int32)
        graph.append(
            (
                d.cumsum(dtype=np.int32) - d,
                d,
                np.array(dest, np.int32),
                np.array(codes, v.U),
            )
        )
    expected = Counter()

    def reflect(row):
        return int(f"{row:0{w}b}"[::-1], 2)

    def keep(a):
        if w == 10:
            scores = [(r[0], r[1]) for r in (a, a[::-1])]
            return scores[0] == min(
                scores + [(reflect(f), reflect(g)) for f, g in scores]
            )
        mats = [a, a[::-1]]
        mats.extend([[reflect(t) for t in r] for r in mats[:]])
        mats.extend(
            [
                [sum(((r[i] >> j) & 1) << i for i in range(5)) for j in range(5)]
                for r in mats[:]
            ]
        )
        scores = [tuple(z & 31 for z in r[:5][::-1]) for r in mats]
        return scores[0] == max(scores)

    def dfs(i, k, a, q):
        if i == h:
            if keep(a):
                packed = [0] * 4
                for t, rows in enumerate((a, q)):
                    for y, r in enumerate(rows):
                        for x in range(w):
                            if r >> x & 1:
                                packed[2 * t + ((x + y + p) % 2)] |= 1 << (
                                    (w * y + x) // 2
                                )
                expected[tuple(packed)] += 1
            return
        for j, row, up, down in arcs[i][k]:
            marks = q + [down]
            if i:
                marks[i - 1] |= up
            dfs(i + 1, j, a + [row], marks)

    dfs(0, 0, [], [])
    got = Counter()
    with redirect_stdout(StringIO()):
        for phase, pack in v.generate(w, graph, 6, p):
            assert phase == p
            got.update(tuple(map(int, t)) for t in zip(*pack))
    assert got == expected and got
    return sum(got.values())


def positive():
    # Exercise narrowing and exact completion with actual candidate labels.
    # The input is the real walk, with H/Q positions fixed as the search oracle.
    a = [0j]
    for m in v.WALK48:
        a.append(a[-1] + v.STEP[m])
    a = [1j * z for z in a]
    a = [z - min(a[i].real for i in v.M) - 1j * min(a[i].imag for i in v.M) for z in a]
    n = 0
    for w, h in ((10, 12),):
        v.init(w, h)
        assert all(0 <= a[i].real < w and 0 <= a[i].imag < h for i in v.M)
        for off in (0, 1):
            z = [u + off for u in a]
            assert all(u.imag < h for i, u in enumerate(z) if i in v.M)
            p = int(z[0].real + z[0].imag) % 2

            def group(labels):
                return np.array(
                    [
                        sum(
                            1 << ((int(z[i].real + v.S * z[i].imag) % 128) // 2)
                            for i in labels
                        )
                    ],
                    v.U,
                )

            pack = [
                group([i for i in label if i % 2 == c])
                for label in (v.H, v.Q)
                for c in (0, 1)
            ]
            roles = [
                [group(v.GG[c][r] + (v.GG[c][3] if r == 2 else [])) for c in (0, 1)]
                for r in range(4)
            ]
            data = v.initial(p, pack, roles)
            D = v.starting(p, data, roles)
            assert v.fast(D, p)
            assert all(group([i])[0] & D[i][0] for i in range(5, 100))
            for i in v.M:
                D[i] = group([i])
            try:
                v.solve(D, p, v.ids)
            except AssertionError as exc:
                assert exc.args[0][0] == "unresolved full walk"
                n += 1
            else:
                raise AssertionError("lost known walk")
    return n


if __name__ == "__main__":
    v.controls()
    for w, h in ((2, 3), (3, 3), (3, 4), (4, 4)):
        n, s = brute(w, h)
        assert s == from_steps(w, h)
        print("subsets", w, h, n, sum(s.values()))
    print("three-step nonadjacent connections", bend_check())
    for w in (10, 11):
        print("width", w, "directed steps and projected walks", steps_on_plane(w))
        print("width", w, "synthetic join checks", [join_check(w, p) for p in (0, 1)])
    print("positive completions", positive())


def corner_budget():
    # Check the identities and bounds even on shapes with pinches and holes.
    board = set(product(range(4), repeat=2))

    def flood(a, z):
        more = {z}
        while True:
            nxt = more | set().union(*(adjacent(t) & a for t in more))
            if nxt == more:
                return more
            more = nxt

    counts = Counter()
    singles = 0
    for mask in range(1, 65536):
        h = {(j % 4, j // 4) for j in range(16) if mask >> j & 1}
        if len(h) < 2 or flood(h, next(iter(h))) != h:
            continue
        if len({x for x, y in h}) < 4 or len({y for x, y in h}) < 4:
            continue
        n = len(h)
        p = sum(len(adjacent(t) - h) for t in h) // 2
        E = p - 8
        padded = set(product(range(-1, 5), repeat=2))
        outside = flood(padded - h, (-1, -1))
        inside = board - h - outside
        unseen = inside.copy()
        holes = 0
        while unseen:
            unseen -= flood(unseen, next(iter(unseen)))
            holes += 1
        interior = sum(adjacent(t) <= h for t in h)
        T = 0
        for t in h:
            ns = adjacent(t) & h
            T += len(ns) == 2 and (
                len({x for x, y in ns}) == 1 or len({y for x, y in ns}) == 1
            )
        corners = Counter()
        d = 0
        for x, y in product(range(3), repeat=2):
            quad = {(x, y), (x, y + 1), (x + 1, y), (x + 1, y + 1)}
            a = quad & h
            if len(a) == 3:
                corners[next(iter(quad - a))] += 1
            if len(a) == 2 and not (adjacent(next(iter(a))) & a):
                d += 1
        assert interior == n - 2 * p + 4 + sum(corners.values()) + T - 4 * holes + 4 * d
        assert sum(corners[t] for t in inside) >= 4 * holes - 2 * d
        outzero = [t for t in outside if len(adjacent(t) & h) >= 2 and not corners[t]]
        cavity = [t for t in inside if len(adjacent(t) & h) >= 2]
        # Taking all these potential sites gives the largest possible deficit.
        deficit = (
            len(outzero)
            + len(cavity)
            + 4 * holes
            - 4 * d
            - sum(corners[t] for t in inside)
        )
        assert deficit <= E - d
        if E <= 2:
            assert deficit <= max(0, E - 1)
        if E == 2 and holes:
            singles += 1
            assert len(inside) == 1 and not (inside & outside)
            u = next(iter(inside))
            extra = sum(len(adjacent(r) & h) == 3 for r in adjacent(u))
            assert extra + T >= 4 - 2 * d
            assert 3 + len(outzero) + 4 - 4 * d - corners[u] < extra + T
        counts[E] += 1
    print("single-hole cases at gap count two", singles)
    return sorted(counts.items())


if __name__ == "__main__":
    print("gap counts", corner_budget())

# Six complete assignments in a second, instrumented traversal of the
# relevant 10a ranges. One byte per label in sorted H + Q order, x + 10*y.
RECORDS = (
    "776d6c76150b01020c161718190f0e0d1b252f393a44434241403f353637382e2d2c2b2a343329281e1f20212223241a584e4d57564c4b555f60616275746a6b",
    "6a747576150b01020c161718190f0e0d1b252f393a44434241403f353637382e2d2c2b2a343329281e1f20212223241a584e4d57564c4b555f606162776d6c6b",
    "0d03020162616b75746a605f5e6869735c52483e3d3334353637384241403f494a4b4c4d43444e4f595857565554535d1f292a20212b2c2218171615000a0b0c",
    "000a0b0162616b75746a605f5e6869735c52483e3d3334353637384241403f494a4b4c4d43444e4f595857565554535d1f292a20212b2c221817161502030d0c",
    "1f1e140a0c16202a2b2c3637383943445349454f59584e4d57616b6a60564c42414b555f69737268675d5e544a403f350d172122232d2e241a19180e00010b15",
    "1f1e140a0c16202a2b2c36404a493f35454f59636d6c62584e443a3938374142434d57616b75746a695f60564c4b55540d172122232d2e241a19180e00010b15",
)


def final_six():
    assert len(set(RECORDS)) == 6
    failed = Counter()
    for raw in RECORDS:
        t = bytes.fromhex(raw)
        assert len(t) == len(set(t)) == 64 and max(t) < 120
        f = {i: (u % 10, u // 10) for i, u in zip(v.M, t, strict=True)}

        def distance(i, j):
            return sum(abs(a - b) for a, b in zip(f[i], f[j]))

        assert all(distance(i, i + 1) == 1 for i in f if i + 1 in f)
        assert all(sum(f[i]) % 2 == i % 2 for i in f)
        assert sum(distance(i, j) == 1 for i in v.H for j in v.H if j > i + 1) == 49
        a, b = next((i, j) for i, j in zip(v.M, v.M[1:]) if distance(i, j) > j - i)
        failed[a, b, distance(a, b)] += 1
    assert failed == {(9, 15, 16): 4, (26, 31, 7): 2}
    return sorted(failed.items())


def recapture(full):
    # Check a complete rerun or just the four marked layouts from the
    # six reference strings. Preserve the original rejection checks.
    old = v.exact_finish
    found = []

    def report(d, p):
        assert p == 0

        def position(i):
            j = d[i].bit_length() - 1
            y, u = divmod(j, 5)
            return y * 10 + u * 2 + ((i ^ p ^ y) & 1)

        found.append(bytes(map(position, v.M)).hex())
        old(d, p)

    v.exact_finish = report
    try:
        if full:
            v.certify(["10a"])
        else:
            # Drop all individual labels and keep only H and Q site masks.
            boards = set()
            for raw in RECORDS:
                m = dict(zip(v.M, bytes.fromhex(raw), strict=True))
                boards.add(
                    tuple(
                        sum(1 << (m[i] // 2) for i in group if i % 2 == c)
                        for group in (v.H, v.Q)
                        for c in (0, 1)
                    )
                )
            assert len(boards) == 4
            v.init(10, 12)
            v.stat.fill(0)
            pack = [np.array(z, v.U) for z in zip(*sorted(boards))]
            data = v.initial(0, pack)
            assert len(data[0]) == 4
            v.main_solve(0, data)
            v.collect(None, 0, 0)
            while v.length[1]:
                v.collect(None, 0, 1)
            assert v.stat[5] == 6
    finally:
        v.exact_finish = old
    assert sorted(found) == sorted(RECORDS)


if __name__ == "__main__":
    import sys

    print("six distance witnesses", final_six())
    recapture(False)
    print("four unlabelled boards regenerate the six records")
    if "--recapture" in sys.argv:
        recapture(True)
        print("full 10a recapture agrees")
```
