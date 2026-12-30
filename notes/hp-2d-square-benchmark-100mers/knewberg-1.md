# S100a at 49 contacts — when can the H cells split?

**Partial result for the [Left to Solve HP benchmark](https://lefttosolve.com/biology/p/hp-2d-square-benchmark-100mers).** Write H for the hydrophobic sites, Q for the nine single P sites between consecutive runs of H, and K for their union. Use edge adjacency and count box dimensions in lattice sites.

If a fold scores at least 49 contacts, K is connected, and its bounding box has width plus height 22, then **H must be connected**. In particular the 11 by 11 and 10 by 12 cases with an empty H row or column, or with two parts meeting only diagonally, drop out. This statement applies to every orientation and aspect ratio.

The verifier actually excludes the following broader class of folds with at least 49 contacts.

* H has k at least two connected components, each with every occupied row and column an interval.
* At most k−1 of the nine Q labels have their two chain neighbours in different H components.

It also checks a 48-contact witness. A full ten-minute optimality proof still needs to rule out the remaining H sets. No new global enclosure or settlement is claimed here.

## Why the box condition works

The code uses zero-based indices. If p is the number of exposed unit sides divided by two, then p equals twice the number of cells less the number of adjacent pairs. It is also the sum of row and column run counts. S100a has 55 H sites and 39 consecutive HH bonds, so p(H) = 71 − C at C nonbonded contacts. For C ≥ 49 this gives p(H) ≤ 22. Each Q touches its two H chain neighbours, hence

    p(H) − p(K) = sum over Q of (number of H neighbours − 2) + number of Q–Q edges.

When K is connected its projections are intervals. With width plus height 22, equality holds throughout 22 ≤ p(K) ≤ p(H) ≤ 22. Thus K has interval rows and columns, every Q has exactly two H neighbours and Q sites never touch by an edge.

If those neighbours lie on a horizontal line, the Q is alone in its column. It separates left from right. The vertical case is identical. Two sites of a single H component therefore cannot have a Q between them on a row or column. Each H component has interval rows and columns.

For a turning Q, rotate and reflect to place its neighbours west and north. If the northwest diagonal cell is occupied, it must be H, since two Q chain triples could not share an H. In that case the neighbours are already connected in H. Otherwise the row of the Q ends at it and the row above starts directly above it. The sole edge between those rows is a bridge. Hence every intercomponent Q connects components across a cut, for straight and turning Q alike. Contracting the H components and keeping the links between them gives a tree, so there are k−1 such Q.

## Counting the corners of a component

Consider one connected component A of H with interval rows and columns. Let n count its cells, I its cells with four neighbours in A, X its vacancies with at least two neighbours in A, and T its cells with exactly two opposite neighbours and no others. Let s be one if n = 1, zero otherwise. Then

    I = n − 2p(A) + 4 + X + T − s.

To see this, represent the cells by closed unit squares. Consecutive rows overlap, so there are no point pinches between diagonally opposite squares. An empty site touching two squares cannot have opposite neighbours by the interval property. For perpendicular neighbours the square between them diagonally must be present by row overlap. Thus each such vacancy gives exactly one concave corner and conversely. There are no holes, so the outer polygon has X + 4 convex corners by the signed sum of turns. A cell with d exposed sides contributes max(0,d−1) to the total 2p(A) − (n−I). This is its number of convex corners except for a straight two-sided cell, which contributes one extra, and an isolated cell, which contributes one less. This proves the identity.

Sum these counts over the components, reusing I, T and s for their totals. Let b count intercomponent Q labels. Every other Q uses a distinct vacancy of its own component. Write e for the number of unused such vacancies, counting separately in each component. Then

    I = 64 − 2p(H) + 4k − s − b + e + T.

Only H labels with no P chain neighbour can be interior. There are 27 such labels, 13 even and 14 odd. Consequently, if b ≤ k−1, then 27 ≥ I ≥ 21 + 3k − s. This rules out k ≥ 3 because s ≤ k and three singleton components cannot hold 55 sites. With k = 2, there is at most one singleton. If b = 0 the inequality requires a singleton, but each isolated single H run in S100a is adjacent in the chain to a Q, which would have to cross. Thus b = 1, p(H) = 22, and

    (27 − I) + e + T = s.

This is the saving. With two nontrivial components every eligible label is interior, every concave corner is used, and there are no straight two-sided cells. If one component is a singleton the other component has just one unit to spend across all three terms.

## What the verifier enumerates

1. For each of the nine possible crossing Q labels remove it from the seven marked chain blocks. The remaining eight blocks cannot individually cross components. Enumerate assignments to the smaller side, placing the two neighbours of the removed Q on opposite sides. When both components are nontrivial, the smaller component has twice its half-perimeter equal to its H count minus its plain H count plus its internal Q count plus four, by the identity above. A singleton has half-perimeter two. The other half-perimeter follows by subtraction from 22. Internal Q vacancies are within the component rectangle. The area bound on both rectangles leaves 29 splits.
2. Generate only the larger H component and its internal Q sites. For a component of half-perimeter p, try every width w at most p/2 with height p−w and enough area. Consecutive H intervals x and y overlap. Columns that end stay closed. If a closed column blocks an unreached extreme, no completion can reach it. At a transition each changed endpoint introduces one candidate corner. The masks ta and tb locate them in the old and new row. Select all or spend the remaining unit to omit one. Charge a straight cell when both vertical neighbours are known, including a final empty row. Reject any H required by two Q sites. The sequence has no HPHPH.
3. The row graph remembers exactly the H count and checkerboard balance still needed, the two Q quotas and the two remaining interior capacities. The colour of the next row flips at each step. A suffix of r rows has imbalance at most r and contributes at most 2r new Q. With F columns still usable and m sites in the current row, there are at most F−m future column starts and F−1 future ends before the last occupied row. Each new Q requires at least one of these changes. The cached remaining Q range uses all allowed local continuations at fixed remaining area before applying the colour tests. Dropping infeasible states preserves every true path.
4. Both checkerboard phases are tried. Reflect to make the first row the numerically smallest among the first, last and their reversals. In a square, first transpose if necessary to make the signed difference of horizontal and vertical second moments about the centre nonnegative. Neither reflection changes this difference. Ties are retained.
5. The component fits injectively into indices x + S y below 128, with odd stride S strictly greater than its width. Store each colour in a separate 64-bit word. Four-neighbour H sites must have plain labels. Each H touching an internal Q must be one of its two chain neighbours by the corner property. A label that also touches an ordinary P has at most two H neighbours. The large-side neighbour of the crossing Q must be a boundary H outside all those internal Q pairs. Every internal Q must have two distinct available H neighbours with support one step farther along either arm where that label also lies in the component. These are necessary tests only.
6. For the walk relaxation use x + S y modulo 128 on the whole plane. Other residues at chain distance r from a large-side label cannot hit an occupied site but may project onto its bit from outside. All outside aliases in the rectangle enlarged by r are restored. At r ≥ 14 all bits are allowed. Sweep both ways from index 5 to 99 with four arrival directions and forbid immediate physical reversals. Each real walk survives even if two projected positions coincide. Only large-side labels participate in the distinct-site tests. Their H and Q domains separately must cover their assigned physical sites by colour. A singleton domain reserves its bit, and a site appearing in just one domain forces that label. If several possibilities persist the solver branches over every bit for one large-side label. Empty domains cannot extend. A complete assignment invokes an exact search over all missing chain gaps on the original lattice, enforcing injectivity and separation of H components. A surviving full walk raises an exception.
7. All board tests use integers. Unsigned bit rotations implement the modular walk. The component masks use ordinary shifts with a spare column. At most 55 cells contribute to a signed square moment and each term has magnitude at most 81. Row batches contain at most 32,768 parents and each has at most 55 interval choices with at most three corner selections per interval. Branching batches have at most 8,192 parents and at most 64 choices each. Graph counts are Python integers. Array offsets use 32-bit signed integers for the much smaller graph and expansion batches. Timing and memory figures have no influence on the search.

## Reproduction and credits

Run `python3 -I verify_split.py` with assertions enabled, Python 3.12 and NumPy 2.2.6. No network, precomputed tables or other files are needed. The final success line concerns only the stated split class. The optional `python3 audit.py` independently checks small instances with the verifier in the same directory.

The control walk comes from [mrcoven94, #472](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/472). The earlier full native searches are [bigdog69-lab, #775](https://github.com/lefttosolve-bio/left-to-solve-biology/issues/775#issuecomment-7731185533) and [Magicalliuning, #1490](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1490). The row and two-colour walk methods build on [Moishepinto, #1344](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1344), [bigdog69-lab, #921](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/921), [Magicalliuning, #1476](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1476) and the feasibility audit in desk note 20968. The new work here is the component calculation, its use to restrict the marked corners of only the larger component, and the associated replay. Prepared with Codex, GPT-6.

## Measured replay

The offline replay completed in **325.79 seconds** of wall time (325.38 seconds CPU), with peak Python RSS of 619,288 KiB. It used an AMD Ryzen 7 255, a single pinned logical CPU, a 2 GiB address-space limit, a read-only Bubblewrap environment, Python 3.12.16 and NumPy 2.2.6. The entire calculation starts from the sequence, the control walk and constants in the file. This is a local partial replay. The official checker for a global interval has not signed off on it.

The larger-component graph counted 269,927,660 paths before symmetry across the distinct parameter groups. There were 59,239,847 board representations after symmetry, retaining ties. Several chain splits can share a board graph. The initial tests sent 72,042,174 board and split pairs to the walk sweep. Of those, 4,631,286 passed the first forward coverage test and 4,401 reached the branching stage after three rounds. There were 0 fixed assignments requiring a gap search and zero unresolved walks.

The separate audit brute-forced the perimeter identity on 1,413 small connected convex shapes and compared the row graph against 926 marked cases across the two colours. It checked 2,870 cell masks and 1,944 projected walks. It also checked the crossing argument on 10,335 small marked examples, including 1,992 with split H. These controls test parts of the implementation, and the proof still requires human review.

Verifier SHA-256 is `9f85ada7c85262b2450bf03aea3e22069fa13c8a258a75db80514fb18bc52482`. The verifier and the optional audit can be copied from the following two Python blocks into the named files.

### verify_split.py

```python
"""A partial S100a exclusion for split H sets. See README.md for hypotheses.

No input tables, no external solver. Requires Python 3.12, NumPy 2 and assertions.
A completed run rules out the class in the README. It does not claim [48,48].
The 48-contact walk comes from mrcoven94 (#472). See also #775, #921,
Moishepinto (#1344) for the two-colour sweep, and Magicalliuning (#1476).
"""

import gc
from functools import cache
import resource
from time import process_time
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required")


def log(*values):
    print(
        *values,
        "CPU",
        round(process_time(), 2),
        "peak_KiB",
        resource.getrusage(0).ru_maxrss,
        flush=True,
    )


def expand(deg):
    end = deg.cumsum(dtype=np.int32)
    ii = np.repeat(np.arange(len(deg), dtype=np.int32), deg)
    return ii, np.arange(len(ii), dtype=np.int32) - (end - deg)[ii]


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


def parts():
    for q in Q:
        blocks = []
        for i in M:
            if i == q:
                continue
            if not blocks or blocks[-1][-1] != i - 1:
                blocks.append([])
            blocks[-1].append(i)
        assert len(blocks) == 8
        for mask in range(1 << len(blocks)):
            s = {i for j, z in enumerate(blocks) if (mask >> j) & 1 for i in z}
            if (q - 1 in s) == (q + 1 in s):
                continue
            t = set(M) - s - {q}
            if len(s & Hset) > 27:
                continue
            yield q, s, t


Hset = set(H)


def info(s):
    n = len(s & Hset)
    i0, i1 = (len(s & set(g[0])) for g in GG)
    h = sum(j % 2 == 0 for j in s & Hset)
    q = len(s) - n
    return (n, h, q, sum(i % 2 == 0 for i in s - Hset), i0, i1)


def cases():
    """Enumerate possible splits by the single crossing Q."""
    g = {}
    for q, s, t in parts():
        n, h, u, v, i, j = info(s)
        p = n - i - j + u + 4
        if n != 1 and p % 2:
            continue
        p = p // 2 if n > 1 else 2
        if len(s) > p * p // 4 or len(t) > (22 - p) ** 2 // 4:
            continue
        g.setdefault((22 - p,) + info(t), []).append((q, s, t))
    return g


def dag(w, per, n, h, u, v, i, j):
    """DAG of all possible marked larger components up to the parity tests.
    x is the previous H row. prev is its overlap with the preceding H row.
    used records H sites on x already assigned to an internal Q. A closed
    column has ended and cannot be re-entered. skip pays for thin sites
    and unused concave corners. The next row starts with even columns of
    the active colour. k0,k1 credit new Q, z0,z1 finalize interiors of x.
    """
    height = per - w
    allcols = (1 << w) - 1
    rows = [((1 << b) - (1 << a)) for a in range(w) for b in range(a + 1, w + 1)]
    N = [x.bit_count() for x in range(1 << w)]
    A = [N[x & 0x555] for x in range(1 << w)]

    def adj(x):
        return (x << 1) | (x >> 1)

    @cache
    def options(x, prev, used, closed, skip):
        out = []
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
            for a, b in [(ta, tb)] + (
                [(ta ^ (1 << z), tb) for z in range(w) if (ta >> z) & 1]
                + [(ta, tb ^ (1 << z)) for z in range(w) if (tb >> z) & 1]
                if skip > waste
                else []
            ):
                r = b | (x & adj(a))
                t = a | (y & adj(b))
                q = N[a] + N[b]
                if N[r] != q or N[t] != q or r & used:
                    continue
                q0 = A[b] + N[a] - A[a]
                out.append(
                    (
                        y,
                        x & y,
                        t,
                        f,
                        skip - waste - int((a, b) != (ta, tb)),
                        a,
                        b,
                        q0,
                        q - q0,
                        N[inter] - A[inter],
                        A[inter],
                    )
                )
        return out

    # best remaining q, at fixed area, accounting for used endpoints
    @cache
    def bound(x, prev, used, closed, skip, r, m):
        if r == 0:
            thin = N[x & (x << 1) & (x >> 1) & ~prev]
            return (
                (0, 0)
                if x | closed == allcols and not m and thin <= skip
                else (50, -50)
            )
        lo = 50
        hi = -50
        for y, pr, t, f, g, a, b, k0, k1, z0, z1 in options(
            x, prev, used, closed, skip
        ):
            s = m - N[y]
            if s < r - 1 or s > (w - N[f]) * (r - 1):
                continue
            lower, h = bound(y, pr, t, f, g, r - 1, s)
            if lower > h:
                continue
            lo = min(lo, lower + k0 + k1)
            hi = max(hi, h + k0 + k1)
        return lo, hi

    graph = [[], []]
    counts = [0, 1]

    @cache
    def extend(x, prev, used, closed, skip, r, m, even, q0, q1, i0, i1):
        low, high = bound(x, prev, used, closed, skip, r, m)
        if not low <= q0 + q1 <= high:
            return 0
        if r == 0:
            return int(m == even == q0 == q1 == 0 and x | closed == allcols)
        edges = []
        for y, pr, t, f, g, a, b, k0, k1, z0, z1 in options(
            x, prev, used, closed, skip
        ):
            s = m - N[y]
            h = even - A[y]
            if s < r - 1 or s > (w - N[f]) * (r - 1) or abs(2 * h - s) > r - 1:
                continue
            d0 = q0 - k0
            d1 = q1 - k1
            l0 = i0 - z0
            l1 = i1 - z1
            if min(d0, d1, l0, l1) < 0 or d0 + d1 > 2 * (r - 1):
                continue
            if d0 + d1 > 2 * (w - N[f]) - N[y] - 1:
                continue
            low, high = bound(y, pr, t, f, g, r - 1, s)
            if not low <= d0 + d1 <= high:
                continue
            c = extend(y, pr, t, f, g, r - 1, s, s - h, d1, d0, l1, l0)
            if c:
                edges.append((y, a, b, c))
        if not edges:
            return 0
        graph.append(edges)
        counts.append(sum(counts[z[-1]] for z in edges))
        return len(graph) - 1

    roots = [
        extend(0, 0, 0, 0, int(n == 54), height, n, *args)
        for args in ((h, v, u - v, i, j), (n - h, u - v, v, j, i))
    ]
    log(
        "w",
        w,
        "n",
        n,
        "count",
        [counts[k] for k in roots],
        len(graph),
        extend.cache_info().currsize,
    )
    bound.cache_clear()
    extend.cache_clear()
    options.cache_clear()
    return roots, graph, counts


U = np.uint64
pc = np.bitwise_count
ALL = U((1 << 64) - 1)


def boards(w, ht, g):
    """Expand DAG paths, keeping a smallest extreme row under reflection."""
    roots, edges, counts = g
    if not any(roots):
        return
    rev = np.array([int(f"{i:0{w}b}"[::-1], 2) for i in range(1 << w)], np.int32)
    d = np.array([len(e) for e in edges], np.int32)
    off = d.cumsum(dtype=np.int32) - d
    row, above, below, child = np.array(
        [e for v in edges for e in v], dtype=np.int32
    ).T.copy()
    lut = np.array(
        [
            [
                [
                    sum(
                        1 << ((y * S + x) // 2)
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

    def visit(y, node, first, h0, h1, q0, q1, m):
        idx, f = expand(d[node])
        z = off[node[idx]] + f
        t = first[idx]
        r = row[z]
        if ht == w:
            m = m[idx] + moment[y, r]
        if y == ht - 1:
            keep = (r >= t) & (rev[r] >= t)
            if ht == w:
                keep &= m >= 0
            k = np.flatnonzero(keep)
            if not len(k):
                return
            idx = idx[k]
            z = z[k]
            r = r[k]
        h0 = h0[idx] | lut[y, 0, r]
        h1 = h1[idx] | lut[y, 1, r]
        q0 = q0[idx] | lut[y - 1, 0, above[z]] | lut[y, 0, below[z]]
        q1 = q1[idx] | lut[y - 1, 1, above[z]] | lut[y, 1, below[z]]
        if y == ht - 1:
            yield h0, h1, q0, q1
        else:
            for start in range(0, len(z), 32768):
                a = slice(start, start + 32768)
                yield from visit(
                    y + 1,
                    child[z[a]],
                    t[a],
                    h0[a],
                    h1[a],
                    q0[a],
                    q1[a],
                    m[a] if ht == w else None,
                )

    if ht == w:
        # A signed second moment, invariant under either reflection.
        moment = np.array(
            [
                [
                    sum(
                        (2 * x - w + 1) ** 2 - (2 * y - w + 1) ** 2
                        for x in range(w)
                        if (r >> x) & 1
                    )
                    for r in range(1 << w)
                ]
                for y in range(ht)
            ],
            dtype=np.int32,
        )
    for p, root in enumerate(roots):
        if not root:
            continue
        z = np.arange(off[root], off[root] + d[root], dtype=np.int32)
        z = z[row[z] <= rev[row[z]]]
        r = row[z]
        zero = lut[0, 0, r] * 0
        for he, ho, qe, qo in visit(
            1,
            child[z],
            r,
            lut[0, 0, r],
            lut[0, 1, r],
            zero,
            zero,
            moment[0, r] if ht == w else None,
        ):
            yield p, (he, ho, qe, qo) if p == 0 else (ho, he, qo, qe)


def setup(w, h):
    global S, L, R
    S = w + 1 + (w % 2)
    assert (h - 1) * S + w <= 128
    L = S // 2
    R = L + 1


def dirs(v, c):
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


def prep(p, pack, t):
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
        a.append(i | np.where(pc(i) < len(t.intersection(GG[c][0])), free, U(0)))
        b.append(free)
        d.append(n)
        e.append(n & ~tri)
    return a, b, d, e


def domains(p, pack, roles, t, q):
    qs = pack[2:]
    d = [ALL] * 100
    for c in (0, 1):
        for j, g in enumerate(GG[c]):
            for i in g:
                if i in t:
                    d[i] = roles[1 if abs(i - q) == 1 else j][c]
        for i in Q:
            if i in t and i % 2 == c:
                d[i] = qs[c]
    return d


def initial(p, pack, roles, t, q):
    n = len(pack[0])
    D = domains(p, pack, roles, t, q)
    ok = np.ones(n, bool)
    for c in (0, 1):
        k = c ^ p
        # Each internal Q has to see one available site for each arm.
        sites = U(0)
        for i in Q:
            if i % 2 == c or i not in t:
                continue
            x = D[i - 1]
            y = D[i + 1]
            if i - 2 in t:
                x = x & nb(D[i - 2], 1 - k)
            if i + 2 in t:
                y = y & nb(D[i + 2], 1 - k)
            D[i - 1] = x
            D[i + 1] = y
            D[i] = z = D[i] & both(x, y, k)
            ok &= z != 0
            sites = sites | z
        ok &= sites == pack[3 - c]
    return ok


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


def make(p, pack, t, q, hm):
    # Residues outside the component may project onto an occupied bit
    # from outside the rectangle. Restore all such possible aliases.
    D = domains(p, pack, prep(p, pack, t), t, q)
    for i in range(5, 100):
        if i in t:
            continue
        c = i % 2
        r = min(abs(i - j) for j in t)
        if r < len(hm):
            D[i] = ~(pack[c] | pack[c + 2]) | hm[r][c ^ p]
        else:
            D[i] = np.full(len(pack[0]), ALL, dtype=U)
    return D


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
    assert depth <= 64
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
        solve(take(B, slice(j, j + 8192)), p, ids, depth + 1)


def certify():
    entries = cases()
    assert sum(map(len, entries.values())) == 29
    count = 0
    for key, vals in sorted(entries.items()):
        p = key[0]
        for w in range(1, p // 2 + 1):
            ht = p - w
            if w * ht < key[1] + key[3]:
                continue
            setup(w, ht)
            g = dag(w, *key)
            if not any(g[0]):
                continue
            hm = halo(w, ht)
            n = 0
            for ph, pack in boards(w, ht, g):
                n += len(pack[0])
                roles = prep(ph, pack, vals[0][2])
                for q, s, t in vals:
                    ok = initial(ph, pack, roles, t, q)
                    k = np.flatnonzero(ok)
                    for start in range(0, len(k), 8192):
                        sl = k[start : start + 8192]
                        D = make(ph, [z[sl] for z in pack], t, q, hm)
                        stat[0] += len(sl)
                        solve(D, ph, blocks(t))
            del g
            gc.collect()
            if n:
                count += n
                log("tested", key, w, n, count, stat[:16].tolist())
    log("done", count, stat.tolist())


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
    core = {fixed[i] for i in keys if i in Hset}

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
            if i in Hset and any(z + u in core for u in STEP.values()):
                continue
            fixed[i] = z
            used.add(z)
            visit(k + 1)
            used.remove(z)

    visit(0)


def controls():
    assert len(SEQ) == 100 and len(H) == 55 and len(Q) == 9 and len(M) == 64
    assert all(i + 2 not in Q for i in Q)
    assert len(GG[0][0]) == 13 and len(GG[1][0]) == 14
    assert all(
        any(i + v in Q for v in (-1, 1)) for i in H if i - 1 not in H and i + 1 not in H
    )
    assert sum(i + 1 in H for i in H) == 39
    assert len(WALK48) == 99
    z = [0j]
    for m in WALK48:
        z.append(z[-1] + STEP[m])
    assert len(set(z)) == 100
    assert sum(dist(z[i] - z[j]) == 1 for i in H for j in H if j > i + 1) == 48
    # Verify the non-reversing sweeps and forced-site rules on the
    # actual witness in all eight orientations. Its shape has p(H)=23.
    for reflection in (False, True):
        for turn in range(4):
            a = [(v.conjugate() if reflection else v) * 1j**turn for v in z]
            corner = min(v.real for v in a) + 1j * min(v.imag for v in a)
            a = [v - corner for v in a]
            p = int(a[0].real + a[0].imag) % 2
            setup(3, 3)
            # Only test the modular walk here. Mark a subset with unique images.
            vals = [(int(v.real + S * v.imag) % 128) for v in a]
            marks = {i for i in M if vals.count(vals[i]) == 1}
            D = [np.array([1 << (r // 2)], U) for r in vals]
            ok = np.ones(1, bool)
            sweep(D, p, 5, 99, ok)
            sweep(D, p, 99, 5, ok)
            check(D, p, blocks(marks), ok)
            assert ok.all() and all(x[0] for x in D)
    # A tiny row- and column-convex component. Two removed opposite corners
    # are disjoint H-P-H sites, and the centre is its unique interior.
    setup(3, 3)
    tiny = dag(3, 6, 7, 3, 2, 2, 1, 0)
    target = sum(1 << (S * y + x) for x, y in [(0, 0), (2, 2)])
    all9 = sum(1 << (S * y + x) for x in range(3) for y in range(3))

    def merge(e, o):
        return sum(
            ((int(r) >> k) & 1) << (2 * k + c)
            for c, r in enumerate((e, o))
            for k in range(8)
        )

    assert any(
        p == 0 and merge(a, b) == (target ^ all9) and merge(c, d) == target
        for p, pack in boards(3, 3, tiny)
        for a, b, c, d in zip(*pack)
    ) or any(
        p == 0 and merge(a, b) == (other ^ all9) and merge(c, d) == other
        for other in [((1 << 2) | (1 << (2 * S)))]
        for p, pack in boards(3, 3, tiny)
        for a, b, c, d in zip(*pack)
    )
    log("48-contact walk, sweeps and toy component checked")


if __name__ == "__main__":
    controls()
    certify()
    print("PASS for the split H class only")
```

### audit.py

```python
"""Development checks for verify_split.py. Independent tiny geometry and path tests."""

from collections import Counter
from itertools import product
from contextlib import redirect_stdout
from io import StringIO
import verify_split as v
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
        if thin or sum(map(len, x.values())) != len(set().union(*x.values())):
            continue
        for phase in (0, 1):

            def even(a):
                return sum((i + j) % 2 == phase for i, j in a)

            counted[
                len(s), even(s), len(x), even(x), even(i), len(i) - even(i), phase
            ] += 1
    for args, expected in counted.items():
        with redirect_stdout(StringIO()):
            roots, g, nums = v.dag(w, w + h, *args[:-1])
        assert nums[roots[args[-1]]] == expected, (
            args,
            nums[roots[args[-1]]],
            expected,
        )
    return nconv, len(counted), sum(counted.values())


def test_directions():
    checks = 0
    for w in range(4, 11):
        for h in range(w, 21 - w):
            v.setup(w, h)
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
    v.setup(w, h)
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
    for w, h in [(2, 3), (3, 3), (3, 4), (4, 4)]:
        print(w, h, "connected convex, signatures, labelled cases", brute(w, h))
    print("site masks", test_directions())
    print("nonreversing walks", test_walks())


def connected_parts(points):
    rest = set(points)
    groups = []
    while rest:
        stack = [rest.pop()]
        group = set(stack)
        while stack:
            z = stack.pop()
            ns = adjacent(z) & rest
            stack.extend(ns)
            rest -= ns
            group.update(ns)
        groups.append(group)
    return groups


def test_bridges(w, h):
    # Generate K without making any assumptions about its H components.
    total = split = 0
    intervals = [set(range(a, b + 1)) for a in range(w) for b in range(a, w)]
    for rows in product(intervals, repeat=h):
        if any(not a & b for a, b in zip(rows, rows[1:])):
            continue
        K = {(x, y) for y, row in enumerate(rows) for x in row}
        cols = [[y for y, row in enumerate(rows) if x in row] for x in range(w)]
        if any(not ys or max(ys) - min(ys) + 1 != len(ys) for ys in cols):
            continue
        options = [u for u in K if len(adjacent(u) & K) == 2]
        for mask in range(1 << len(options)):
            Q = {u for i, u in enumerate(options) if (mask >> i) & 1}
            H = K - Q
            if any(len(adjacent(u) & H) != 2 for u in Q):
                continue
            if any(len(adjacent(u) & Q) > 1 for u in H):
                continue
            total += 1
            parts = connected_parts(H)
            owner = {u: i for i, A in enumerate(parts) for u in A}
            b = sum(len({owner[u] for u in adjacent(z) & H}) == 2 for z in Q)
            assert b == len(parts) - 1
            if b:
                split += 1
            for A in parts:
                for d in (0, 1):
                    for x in {u[d] for u in A}:
                        line = {u[1 - d] for u in A if u[d] == x}
                        assert len(line) == max(line) - min(line) + 1
    return total, split


if __name__ == "__main__":
    print("4 by 4 marked cases and splits", test_bridges(4, 4))
```
