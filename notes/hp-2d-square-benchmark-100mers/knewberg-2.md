# S100a at 49 contacts with connected H, w + h = 22 and w ≤ 9

**Partial computational result for the [square HP benchmark](https://lefttosolve.com/biology/p/hp-2d-square-benchmark-100mers).** Write H for the hydrophobic sites and let w ≤ h be the side lengths of their tight box, counted in lattice sites. Use edge adjacency. If H is connected and w + h = 22, a fold with at least 49 contacts would have to use **10 × 12 or 11 × 11**. The program checks the 48-contact example and rules out the smaller widths on this line.

The [earlier split-H note](https://github.com/knewberg/left-to-solve-biology/blob/b80f825b002890450998450d374f65cf207bc36f/notes/hp-2d-square-benchmark-100mers/knewberg-1.md) separately shows that if K is connected and w + h = 22 then any fold scoring at least 49 has connected H. K consists of H and the nine single P sites with H on both sides in the sequence. Those sites are called Q below. This new replay handles 8 × 14 and 9 × 13 in particular. The narrower cases overlap [Moishepinto, #1344](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1344).

**Scope.** This replay stands on its own for connected H. It leaves 10 × 12 and 11 × 11, boxes with w + h ≤ 21 and the treatment of disconnected H outside its scope. The separate replays have separate timings. There is no claim of a global upper bound of 48 or of a new interval. The previously reported native searches are credited below.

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
5. To remove reflections, interpret the first two H row masks as a pair of integers, with the first row more significant. Require this pair to be lexicographically least among it, its horizontal reflection, the last two rows read upwards and their horizontal reflection. Every reflection orbit has a minimum, and all ties remain. The program joins partial paths at a fixed depth by graph node. Each suffix stores the smaller of the two bottom scores. Sorting by node then descending score makes all compatible suffixes with score at least the top score a contiguous range. The loop visits every pair in these ranges. The two H masks and two Q masks of each pair are combined by OR, including the Q choices straddling the join.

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

* U16 and U88 each have one R and one N neighbour. R31–R32 and N55–N56 require adjacent pairs. Five N of each colour touch U in the chain. Eight even and six odd U lie between two U. Four even N (38, 42, 44, 58) and three odd N (19, 23, 53) touch U runs of at least three, as do R64, R76 and R82.
* The two required arms of each Q need distinct supporting neighbours. For example Q18 needs the N of an R-U-N triple and an N starting three U. Q43 needs two such long arms. The function named opposite keeps a candidate for one arm only if there can be a different site for the other. If the candidate itself belongs to the other arm's set, two neighbours in that set are necessary. This also applies to the two passes in fast. The two sequences N19–U–U–U–N23 and N38–U–U–U–N42 forbid reversal between the U steps. The N55–N56 pair must link Q54 and Q57.
* Each labelled site must have support. Several subsets of labels must jointly have at least their size in distinct sites. This includes the five odd R, the five even R and smaller subgroups. When a Q domain has one element, other Q labels must avoid it. The tests need only preserve a true assignment. A positive control feeds the 48-contact walk's actual role sets to these filters since that example has a different perimeter.
* For the two P steps between H32 and H35, and between H82 and H85, enumerate all non-reversing three-edge connections through free cells in the box. If one of the two intermediate positions is outside, so is the other. An outside cell has at most one inside neighbour and returning there would repeat a site. In this case the H ends must be adjacent along a box edge, an extra alternative in bridge.
* For the runs of five, four and six ordinary P between H9 and H15, H26 and H31, H89 and H96, respectively, pp also tracks positions on a copy of the box boundary. Enter and leave that copy by one step at the same boundary cell. For any real outside excursion, clamp both coordinates to the box. The first and last outside cells clamp to the exit and return cells. The intervening path clamps to a walk along the boundary with possible stationary steps. The number of stationary steps is even by checkerboard parity since the exit and return each change parity once. Replace pairs of stationary steps by two-step backtracks anywhere on the boundary walk. This gives the same length in the relaxed graph. Inside steps avoid H and Q. The outside copy has no occupancy constraints.

## Walk search and arithmetic

Map a cell (x,y) to x + Sy with S the smallest odd integer at least w. The rectangular index is below 128, so each colour fits injectively in one unsigned 64-bit word after division by two and rounding down. When S equals w, horizontal moves are masked at both edges. When S exceeds w, a spare column catches the extra bits. Every physical domain is intersected with its sites in the rectangle. The function fast makes forward and backward passes along the chain with the Q rule above, restricting consecutive marked sites to physical neighbours. Here and in the later search, the four groups of H and Q by colour must cover all their respective sites.

For ordinary P runs and the later direction-sensitive sweeps, project the entire plane by reducing x + Sy modulo 128. An ordinary P at chain distance r from its nearest marked label is in the rectangle enlarged by r on each side. It cannot use a marked site, but any outside image could coincide with a marked bit. Restore every such image. This preserves every true walk. The initial relaxation starts at residue 5, leaving the first five labels for exact completion. Each directional sweep keeps the possible last steps at each residue, forbidding immediate reversal of the physical direction. Bit rotations implement all four moves even at an alias.

The H and Q labels cannot share a bit within a colour. The two types occupy disjoint sets. A single-site domain reserves that site. A site covered by a unique label forces that label, and two such sites for the same label are impossible. After three forward and backward rounds, branch over every remaining bit of one smallest nonsingleton domain, repeating two rounds on each child. A zero domain cannot extend. The variable named depth is a batch flag distinguishing the original and subsequent rounds. The collector processes descendants repeatedly until both queues are empty, before changing phase. Each child fixes at least one more label. A complete assignment triggers enumeration of the missing P segments on the actual lattice, checking site distinctness and distance to the next fixed end, including the six initial P. Any full walk raises an exception.

The structural index and quotas have disjoint bit fields. Row masks occupy at most nine bits, total area at most 55, one-colour count at most 28, Q quota at most five per colour and interior capacity at most 14. High bits of a state index are discarded only when extracting the low fields. The available-area word can safely discard positions above 63. The temporary negative indices for an overspent Q quota select an unused result that is discarded by the nonnegativity test. The largest retained path total at a root phase is below 1.43 billion. Each trimmed node has a reachable prefix, so its completions are bounded by that total. Counts and cumulative join lengths use 64-bit integers. Individual row expansions, node offsets and branch batches fit signed 32-bit offsets. Even the full unreflected phase count bounds the size of each trimmed path expansion. The largest untrimmed layer in this computation has under seven million retained transitions, and the untrimmed expansions are chunked. Unsigned subtraction for extracting a low bit is modular. All geometric decisions are integer operations. The control and exact finish use complex coordinates with small exactly represented integral components. Resource readings have no influence on pruning.

## Reduction for the next line of boxes

This observation reduces a remaining case. Its exclusion is still open in this replay. Suppose H is connected, C = 49 and w + h = 21. Now p(H) = 22 exceeds the sum of the box sides by exactly one. After transposing if needed, precisely one row has two runs. All other rows and every column are intervals. Let g be the number of empty cells strictly between those two runs.

**Filling that gap always produces a connected set with interval rows and columns.** Take a simple H path between the two runs and consider the subpath from its last visit to the first run before its first visit to the second. This subpath leaves their row and returns from the same side. The adjacent row on that side touches both runs and therefore spans the whole gap, including its two flanking H cells. Column convexity forces the adjacent row on the other side, if present, to avoid every gap column. Filling the gap thus extends existing column intervals. For enumeration, one may start from a convex set of 55 + g cells of half-perimeter 21, then remove one internal row segment of this form and check connectivity, both colour counts and the two-run condition.

There are no holes since columns are intervals. There are also no diagonal pinches. Two adjacent unsplit rows overlap. At the split, the spanning neighbour covers the gap and overlaps both runs. The other neighbour overlaps a run and cannot enter the gap. In each case a diagonal pair of H in consecutive rows must have at least one of its other two square corners occupied.

Thus every perpendicular pair at a vacancy still contributes a concave corner. An opposite pair is possible only at a gap of length one, where the spanning neighbour gives the vacancy a third H neighbour and hence two concave corners. Using V for the count of distinct vacancies with at least two H neighbours gives the revised identity

    (27 − I) + (V − 9) + T + [g = 1] = 3.

A Q with an extra H neighbour, or a pair of adjacent Q sites, would force p(K) = 21 and all K rows to be intervals. Then the gap must be filled entirely by Q. Only its two ends can have two or more H neighbours. Consequently the exceptional cases to handle are a single Q in a length-one gap, with any two of the three H neighbours chosen for the chain, or two Q filling a length-two gap. In particular, blindly treating every H next to a Q as a forced chain neighbour would be unsound on this next line.

## Reproduction and credit

Run `python3 -I verify_connected.py` with Python 3.12, NumPy 2.2.6, assertions enabled, and `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`. No external solver, input tables or network are required. The last line states the limited class that passed. The optional `python3 audit.py` uses the verifier in the same directory and compares small instances against direct subsets, checks actual paths, and compares the two-half join against an uncut width-six traversal.

The witness is from [mrcoven94, #472](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/472). Earlier full native search reports are [bigdog69-lab, #775](https://github.com/lefttosolve-bio/left-to-solve-biology/issues/775#issuecomment-7731185533) and [Magicalliuning, #1490](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1490). The row and two-colour methods build on [Moishepinto, #1344](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1344), [bigdog69-lab, #921](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/921), [Magicalliuning, #1476](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1476), desk notes 20968, 22993 and 23176, and the split-component argument and walk code in knewberg-1. The contribution here is the connected three-unit enumeration, the joined path replay with short chain tests and the resulting partial exclusion. Prepared with Codex, GPT-6.

## Measured replay

The full local replay for this connected class took **445.03 seconds** wall time (444.8 seconds of process CPU time) with peak Python resident memory of 1,611,608 KiB. It ran offline in a read-only Bubblewrap environment on one pinned logical CPU of an AMD Ryzen 7 255 with a 2 GiB address-space limit and a 600-second timeout, using Python 3.12.16 and NumPy 2.2.6. The Python process reports its own peak via getrusage. The outer timing wrapper measures the launcher separately. The time covers building all tables, checking the witness and completing all widths in one process. The independent development checks below are separate. Timing on other machines may differ. No public CI acceptance or third-party sign-off is claimed.

| Box | Before symmetry | Retained | After local tests | After fast passes | After three rounds | Full assignments |
|---|---:|---:|---:|---:|---:|---:|
| 4 × 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 × 17 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 × 16 | 678,676 | 196,674 | 46,360 | 15,762 | 1,837 | 0 |
| 7 × 15 | 53,625,144 | 14,393,064 | 1,332,038 | 353,505 | 25,599 | 0 |
| 8 × 14 | 640,926,920 | 166,106,935 | 9,208,059 | 1,860,125 | 102,017 | 0 |
| 9 × 13 | 2,839,341,500 | 726,163,188 | 28,969,705 | 5,119,146 | 227,532 | 0 |
| Total | 3,534,572,240 | 906,859,861 | 39,556,162 | 7,348,538 | 356,985 | 0 |

The first two numerical columns count H layouts with marked Q positions and checkerboard phase. Reflection ties survive. The next columns count the remaining original layouts at each stage. Descendant search exhausts the final possibilities. No full H and Q assignment required a completion search.

The optional audit matched the row generator against direct subset enumeration on 1,413 small connected convex shapes with 8,367 admissible markings. An independent traversal of the width-six graph agreed on all 196,674 retained representations including multiplicity. The audit checked 587 board sites, 15,348 short paths and 1,944 projected non-reversing walks. Four placements of the known walk with its true roles and fixed marked labels triggered the expected full-walk detection. The extra-run identity was checked separately on 1,010 connected 4 × 4 examples, including 896 with a length-one gap.

Verifier SHA-256 is `2e6e919aaa3fae7e0fbcf6d3c2627dd98a700995f8ba26a404a6332707410f8f`. Save the Python blocks under the indicated names.

### verify_connected.py

```python
"""Connected H in boxes w + h = 22, w <= h, w <= 9. Partial S100a proof.
Run with Python 3.12 and NumPy 2.2.6. All tables are generated on replay.
The 48-contact control is from mrcoven94 (#472). See also #775, #921,
Moishepinto (#1344), Magicalliuning (#1476 and #1490) and knewberg-1.
"""

import gc

from time import process_time
import numpy as np
import resource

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


def build(w, phases=(0, 1)):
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
        current, child = np.unique(np.concatenate(jj), return_inverse=True)
        dag.append(
            (
                np.concatenate(ii),
                child.astype(np.int32),
                np.concatenate(ee),
                len(current),
            )
        )
        log("layer", level, len(current), len(child))
        del ii, jj, ee, child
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
    assert tuple(p) == EXPECTED[w]
    return result[::-1]


def generate(w, g, cut):
    ht = len(g)
    stride = w + 1 if w % 2 == 0 else w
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

    def halves(node, y1, y2, top):
        source = None
        z = np.zeros(len(node), dtype=U)
        data = [z] * 4
        for y in range(y1, y2):
            o, d, t, code = g[y]
            i, f = expand(d[node])
            pos = o[node[i]] + f
            if y1 == y == 0:
                v = (code[pos] & allcols).astype(np.int32)
                mask = v <= rev[v]
                pos = pos[mask]
                i = i[mask]
            node = t[pos]
            j = code[pos]
            data = append(data, i, y, j)
            r = (j & allcols).astype(np.int32)
            if top:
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
    for p in range(2):
        ix, top, hs = halves(np.array([p], np.int32), 0, cut, True)
        order = np.argsort(ix, kind="stable")
        ix = ix[order]
        top = top[order]
        hs = [v[order] for v in hs]
        base, starts = np.unique(ix, return_index=True)
        log("prefix", p, len(ix), len(base))
        off = counts[base].cumsum()
        cuts = np.unique(
            np.r_[0, off.searchsorted(np.arange(250000, off[-1], 250000)), len(base)]
        )
        for low, up in zip(cuts, cuts[1:]):
            sel = base[low:up]
            nodes, bottom, bs = halves(sel, cut, ht, False)
            keys = (nodes.astype(np.int64) << (2 * w)) - bottom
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
                    keys, (uu.astype(np.int64) << (2 * w)) - top[s:end], side="right"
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
        del ix, top, hs, order, starts, base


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
    S = w + 1 - (w % 2)
    assert (h - 1) * S + w <= 128
    L = S // 2
    R = L + 1


def dirs(v, c):
    if tight:
        if c:
            return v & leftmask[c], (v & rightmask[c]) << 1, v >> L, v << R
        return (v & leftmask[c]) >> 1, v & rightmask[c], v >> R, v << L
    if c:
        return v, v << 1, v >> L, v << R
    return v >> 1, v, v >> R, v << L


def nb(v, c):
    a, b, d, e = dirs(v, c)
    return a | b | d | e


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
        left = a | d | e
        r = b | d | e
        u = a | b | d
        t = a | b | e
        if k:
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
    v = (pc(xe) >= 2) & (xo != 0)
    stat[66] += len(v)
    # R31-R32, N55-N56 and the two R-U-N triples.
    m = ue & both(ro, no, q)
    nr = no & nb(m, p)
    r = ro & nb(m, p)
    v &= (pc(nr) >= 2) & (pc(r) >= 2) & (pc(m) >= 2)
    v &= (re & nb(ro, q) != 0) & (ne & nb(no, q) != 0)
    # Ability of internal N to reach plain sites.
    le = ne & nb(uo, q)
    lo = no & nb(ue, p)
    v &= (pc(le) >= 5) & (pc(lo) >= 5)
    # U arms at the ends of U runs of lengths 3, 5 or 8.
    coree = ue & two(uo, q)
    coreo = uo & two(ue, p)
    v &= (pc(coree) >= 8) & (pc(coreo) >= 6)
    long_o = uo & nb(coree, p)
    long_e = ue & nb(coreo, q)
    le3 = ne & nb(long_o, q)
    lo3 = no & nb(long_e, p)
    v &= (pc(le3) >= 4) & (pc(lo3) >= 3)
    v &= pc(re & nb(long_o, q)) >= 3
    v &= (x & nb(lo, q) == x) & (pc(y & nb(le3, p)) >= 3) & (y & two(le3, p) != 0)
    k = np.flatnonzero(v)
    stat[67] += len(k)
    if not len(k):
        return None
    he, ho, x, y, ue, uo, re, ro, ne, no, xe, xo, nr, le, lo, le3, lo3, long_o = (
        z[k]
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
            nr,
            le,
            lo,
            le3,
            lo3,
            long_o,
        )
    )
    e = box[p] & ~(he | x)
    o = box[q] & ~(ho | y)
    # simultaneous length-three bridges
    r32 = re & nb(ro, q)
    r82 = re & nb(long_o, q)
    r35 = ro & bridge(r32, p, o, e)
    h85 = xo & bridge(r82, p, o, e)
    n36 = ne & nb(r35, q)
    a = ne & nb(ro, q)
    b = no & nb(re, p)
    z18 = x & both(lo3, nr, q)
    z24 = x & both(lo3, b, q)
    z86 = x & both(h85, nr, q)
    z54 = x & both(lo3, no & nb(ne, p), q)
    z7 = y & both(xe, a, p)
    z37 = y & both(le3, n36, p)
    z43 = y & two(le3, p)
    z57 = y & both(le3, ne & nb(no, q), p)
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
            m[k],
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
    r31 = ro & nb(r32, p)
    x85 = xo & nb(z86, p)
    h82 = r82 & bridge(x85, q, e, o)
    x96 = xe & nb(z97, q)

    def pp(a, c, N):
        # b is a shadow of the outside walk on the edge, one move behind.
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
    # The first group still needs the previous selection kept.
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


def check_all(w, g, cut):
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

    for r, (p, pack) in enumerate(generate(w, g, cut)):
        if phase != p:
            finish()
            phase = p
        k = initial(p, pack)
        if k and len(k[0]):
            buf.append(k)
            n += len(k[0])
            if n >= 15000:
                flush()
        if r % 4000 == 0:
            log(r, stat[66:73].tolist(), stat[:10].tolist())
    finish()
    assert not any(length) and not any(pending) and stat[8] == stat[72]
    log("done", w, stat[66:73].tolist(), stat[:10].tolist())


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
            if (h - 1) * (w + 1 - w % 2) + w > 128:
                continue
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


# Independent development census. Equality is checked before removing symmetry.
EXPECTED = {
    4: (0, 0),
    5: (0, 0),
    6: (339338, 339338),
    7: (26783952, 26841192),
    8: (320463460, 320463460),
    9: (1415306728, 1424034772),
}


def certify():
    controls()
    for w in range(4, 10):
        stat.fill(0)
        log("width", w)
        g = build(w)
        if g:
            check_all(w, g, {6: 9, 7: 9, 8: 8, 9: 7}[w])
        else:
            assert EXPECTED[w] == (0, 0)
            log("empty", w)
        del g
        gc.collect()
    log("completed")
    print("PASS only for connected H with w+h=22 and min(w,h)<=9")


if __name__ == "__main__":
    certify()
```

### audit.py

```python
"""Development checks for verify_connected.py. Independent tiny geometry and path tests."""

from collections import Counter
from itertools import product
import verify_connected as v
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


def test_directions():
    checks = 0
    for w in range(4, 10):
        for h in [22 - w]:
            v.init(w, h)
            for a in product(range(w), range(h)):

                def bit(u):
                    return 1 << ((u[0] + v.S * u[1]) // 2)

                z = np.array([bit(a)], np.uint64)
                for dest, unpacked in zip(
                    [
                        (a[0] - 1, a[1]),
                        (a[0] + 1, a[1]),
                        (a[0], a[1] - 1),
                        (a[0], a[1] + 1),
                    ],
                    v.dirs(z, sum(a) % 2),
                ):
                    x, y = dest
                    if 0 <= x < w and 0 <= y < h:
                        assert bit(dest) == int(unpacked[0])
                checks += 1
    return checks


def test_walks():
    w, h = 9, 11
    v.init(w, h)
    # All walks of six nonreversing steps, including outside positions,
    # in both directions, and starting on both colours.
    walks = [[0j]]
    for _ in range(6):
        walks = [
            z + [z[-1] + d]
            for z in walks
            for d in v.STEP.values()
            if z[-1] + d not in z[-2:]
        ]
    for phase in (0, 1):
        D = [
            np.array(
                [
                    1 << (((phase + int(z[i].real) + v.S * int(z[i].imag)) % 128) // 2)
                    for z in walks
                ],
                np.uint64,
            )
            for i in range(7)
        ]
        ok = np.ones(len(walks), bool)
        v.sweep(D, phase, 0, 6, ok)
        v.sweep(D, phase, 6, 0, ok)
        assert ok.all()
    return len(walks) * 2


if __name__ == "__main__":
    v.controls()
    for w, h in [(2, 3), (3, 3), (3, 4), (4, 4)]:
        n, c = brute(w, h)
        assert c == from_steps(w, h)
        print(w, h, "shapes", n, "marked", sum(c.values()))
    print("cell checks", test_directions())
    print("nonreversing walks", test_walks())


def check_join():
    # Compare every retained width-six board with an uncut DFS of the DAG.
    from contextlib import redirect_stdout
    from io import StringIO

    with redirect_stdout(StringIO()):
        g = v.build(6)
    rev = [int(f"{r:06b}"[::-1], 2) for r in range(64)]
    bits = [
        [
            [
                sum(
                    1 << ((x + 7 * y) // 2)
                    for x in range(6)
                    if (r >> x) & 1 and (x + y) % 2 == c
                )
                for r in range(64)
            ]
            for c in range(2)
        ]
        for y in range(16)
    ]
    seen = Counter()
    rows = []

    def walk(p, n, e, o, a, b):
        t = len(rows)
        if t == 16:
            first, second = rows[:2]
            last, pen = rows[-1], rows[-2]
            if (first, second) == min(
                (first, second),
                (rev[first], rev[second]),
                (last, pen),
                (rev[last], rev[pen]),
            ):
                seen[(p, e, o, a, b) if p == 0 else (p, o, e, b, a)] += 1
            return
        off, deg, dest, code = g[t]
        for k in range(off[n], off[n] + deg[n]):
            u = int(code[k])
            r = u & 63
            old = (u >> 6) & 63
            new = u >> 12
            rows.append(r)
            walk(
                p,
                dest[k],
                e | bits[t][0][r],
                o | bits[t][1][r],
                a | bits[t - 1][0][old] | bits[t][0][new],
                b | bits[t - 1][1][old] | bits[t][1][new],
            )
            rows.pop()

    for p in (0, 1):
        walk(p, p, 0, 0, 0, 0)
    size = sum(seen.values())
    with redirect_stdout(StringIO()):
        for p, pack in v.generate(6, g, 9):
            for row in zip(*pack):
                key = (p, *map(int, row))
                assert seen[key] > 0
                seen[key] -= 1
    assert not any(seen.values())
    return size


def bridges():
    # Test every nonreversing length-three walk on empty rectangles, allowing exits.
    count = 0
    for w in range(4, 10):
        h = 22 - w
        v.init(w, h)
        for start in product(range(w), range(h)):

            def bit(u):
                return 1 << ((u[0] + v.S * u[1]) // 2)

            c = sum(start) % 2
            mask = int(
                v.bridge(np.array([bit(start)], v.U), c, v.box[1 - c], v.box[c])[0]
            )
            for a in adjacent(start):
                for b in adjacent(a) - {start}:
                    for t in adjacent(b) - {a}:
                        if 0 <= t[0] < w and 0 <= t[1] < h:
                            assert bit(t) & mask
                            count += 1
    return count


def positive():
    # Exercise all narrowing and branching stages with actual candidate labels.
    # The input is the real walk, with H/Q positions fixed as the search oracle.
    a = [0j]
    for m in v.WALK48:
        a.append(a[-1] + v.STEP[m])
    a = [1j * z for z in a]
    a = [z - min(a[i].real for i in v.M) - 1j * min(a[i].imag for i in v.M) for z in a]
    n = 0
    for w, h in ((8, 14), (9, 13)):
        v.init(w, h)
        assert all(0 <= a[i].real < w and 0 <= a[i].imag < h for i in v.M)
        for off in (0, 1):
            z = [u + off * 1j for u in a]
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
    print("short bridges", bridges())
    print("control completions detected", positive())
    print("width-six boards from independent DFS", check_join())


def one_extra_run(w, h):
    # Independent check of the additional geometric lemma outside the replay.
    board = set(product(range(w), range(h)))
    total = single = 0

    def runs(xs):
        return sum(t - 1 not in xs for t in xs)

    for b in range(1, 1 << (w * h)):
        s = {t for t in board if b >> (w * t[1] + t[0]) & 1}
        cols = [{y for x, y in s if x == i} for i in range(w)]
        if any(runs(a) != 1 for a in cols):
            continue
        rows = [{x for x, y in s if y == i} for i in range(h)]
        if not all(rows) or sum(map(runs, rows)) != h + 1:
            continue
        component = {next(iter(s))}
        while (
            more := component | set().union(*(adjacent(a) & s for a in component))
        ) != component:
            component = more
        if s != component:
            continue
        total += 1
        t = next(i for i, r in enumerate(rows) if runs(r) == 2)
        r = rows[t]
        gap = set(range(min(r), max(r) + 1)) - r
        one = len(gap) == 1
        single += one
        spanning = gap | {min(gap) - 1, max(gap) + 1}
        assert sum(spanning <= rows[u] for u in (t - 1, t + 1) if 0 <= u < h) == 1
        filled = s | {(x, t) for x in gap}
        assert all(runs({y for x, y in filled if x == i}) == 1 for i in range(w))
        v = [a for a in board - s if len(adjacent(a) & s) >= 2]
        assert sum(len(adjacent(a) & s) == 3 for a in v) == one
        assert all(len(adjacent(a) & s) <= 3 for a in v)
        thin = sum(
            len(q) == 2 and (len({x for x, y in q}) == 1 or len({y for x, y in q}) == 1)
            for q in (adjacent(a) & s for a in s)
        )
        interior = sum(adjacent(a) <= s for a in s)
        assert interior == len(s) - 2 * (w + h + 1) + 4 + len(v) + one + thin
    return total, single


if __name__ == "__main__":
    print("one extra horizontal run, of which gap length one", one_extra_run(4, 4))
```
