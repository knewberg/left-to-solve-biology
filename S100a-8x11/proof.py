"""S100a. Exclude one M–M edge, C=49, hole-free K, 8x11, p(K)=21. Python 3.12 and NumPy 2.2.6.
Run with no arguments for the one-edge exclusion.
Pass 22 for all hole-free K layouts at p(K)=22 in this box.
Each command is a separate partial result. See README.md. Control by mrcoven94 (#472).
"""
import sys
from functools import lru_cache
from itertools import combinations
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
    assert int(deg.sum(dtype=np.int64)) < 2**31
    end = deg.cumsum(dtype=np.int32)
    ii = np.repeat(np.arange(len(deg), dtype=np.int32), deg)
    off = np.arange(len(ii), dtype=np.int32) - (end - deg)[ii]
    return ii, off


def layouts(w, g, p, marked=False):
    h = len(g)
    init(w, h)
    # Use 3 entire rows, taken from the outside inward.
    F = (1 << w) - 1
    rev = np.array([int(f"{x:0{w}b}"[::-1], 2) for x in range(F + 1)], np.int64)
    lut = np.array(
        [
            [
                [
                    sum(
                        1 << ((x + y * S) // 2)
                        for x in range(w)
                        if (x + y) % 2 == c and r >> x & 1
                    )
                    for r in range(F + 1)
                ]
                for c in (p, 1 - p)
            ]
            for y in range(h)
        ],
        U,
    )

    def half(n, lo, hi):
        a = b = np.zeros(len(n), U)
        code = np.zeros(len(n), U)
        source = np.arange(len(n), dtype=np.int32)
        for y in range(lo, hi):
            start, d, t, row = g[y]
            i, f = expand(d[n])
            e = start[n[i]] + f
            n = t[e]
            r = row[e]
            a = a[i] | lut[y, 0, r]
            b = b[i] | lut[y, 1, r]
            code = (code[i] << w) | r.astype(U)
            source = source[i]
        return n if lo == 0 else source, a, b, code

    cut = h // 2
    ix, a, b, t = half(np.array([0], np.int32), 0, cut)

    def reflect(r):
        return sum((rev[(r >> (w * i)) & F] << ((2 - i) * w)) for i in range(3))

    top = (t >> ((cut - 3) * w)).astype(np.int64)
    if marked:
        j = np.flatnonzero(
            top <= sum((rev[(top >> (w * y)) & F] << (w * y)) for y in range(3))
        )
        ix, a, b, t, top = [v[j] for v in (ix, a, b, t, top)]
    count = np.ones(1, np.int64)
    for o, d, z, r in g[cut:][::-1]:
        count = np.add.reduceat(count[z], o)
    log("halves", w, len(ix), int(count.max()))
    assert count.max() <= 3000000 and len(ix) < 2**31
    pos = np.argsort(ix, kind="stable").astype(np.int32)
    ix, a, b, t, top = [v[pos] for v in (ix, a, b, t, top)]
    st = np.flatnonzero(np.r_[True, ix[1:] != ix[:-1]])
    roots = ix[st]
    st = np.r_[st, len(ix)]
    cs = count[roots].cumsum()
    cuts = np.unique(
        np.r_[0, cs.searchsorted(np.arange(250000, cs[-1], 250000)), len(cs)]
    )

    for l, r in zip(cuts, cuts[1:]):
        sel = roots[l:r]
        assert count[sel].sum() < 2**31
        src, c, d, z = half(sel, cut, h)
        low = z.astype(np.int64) & ((1 << (w * 3)) - 1)
        v = reflect(low)
        if marked:
            v = np.minimum(
                v, sum((low >> (w * i) & F) << ((2 - i) * w) for i in range(3))
            )
        keys = (src.astype(np.int64) << 27) - v
        j = np.argsort(keys, kind="stable").astype(np.int32)
        keys, c, d, z = [x[j] for x in (keys, c, d, z)]
        first = st[l]
        last = st[r]
        ns = ix[first:last]
        source = np.searchsorted(sel, ns)
        beg = np.r_[0, count[sel].cumsum()[:-1]][source].astype(np.int32)
        nd = np.searchsorted(
            keys, (source << 27) - top[first:last], side="right"
        ).astype(np.int32)
        lengths = nd - beg
        assert (lengths >= 0).all() and lengths.sum() < 2**31
        sums = lengths.cumsum()
        split = np.unique(
            np.r_[0, sums.searchsorted(np.arange(65536, sums[-1], 65536)), len(sums)]
        )
        for low, up in zip(split, split[1:]):
            i, f = expand(lengths[low:up])
            if not len(i):
                continue
            i += int(low)
            k = beg[i] + f
            i += int(first)
            yield a[i] | c[k], b[i] | d[k]


def dense_roles(p, pack):
    # All nine Q have exactly two H neighbours in this pattern. Every
    # H adjacent to Q therefore has an arm label and no other H can.
    a, b, n, e = [], [], [], []
    ok = True
    for c in (0, 1):
        k = p ^ c
        h = pack[c]
        o = pack[1-c]
        q = pack[3-c]
        pins = h & nb(q, 1-k)
        assert np.all(pc(pins) == 10 - 2*c)
        free = h & ~pins
        out = ~deg(o | q, 1-k)[1]
        r = free & out
        a.append(np.where(pc(r)==5, free ^ r, free))
        b.append(r)
        n.append(pins)
        e.append(pins & out)
        ok = ok & (pc(r) >= 5)
    return (a, b, n, e, b), ok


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
    S = 13 if h <= 9 else 11
    assert (h - 1) * S + w <= 128
    L = S // 2
    R = L + 1


def dirs(v, c):
    if c:
        return v, v << 1, v >> L, v << R
    return v >> 1, v, v >> R, v << L


def nb(v, c):
    if c:
        return v | (v << 1) | (v >> L) | (v << R)
    return v | (v >> 1) | (v >> R) | (v << L)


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
    assert depth < 32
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
    fixed = {}
    for i, bit in assignment.items():
        assert bit.bit_count() == 1
        y, x = divmod(2 * (bit.bit_length() - 1) + (phase ^ (i & 1)), S)
        fixed[i] = x + 1j * y
    if len(set(fixed.values())) < len(fixed):
        stat[6] += 1
        return
    stat[5] += 1
    print(
        "assignment",
        phase,
        bytes(int(fixed[i].real + 16 * fixed[i].imag) for i in M).hex(),
        flush=True,
    )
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
    global edge, box, hm, ids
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

    edge = mask(lambda x, y: x in (0, w - 1) or y in (0, h - 1))
    box = mask(lambda x, y: True)
    hm = halo(w, h)
    ids = [[i for i in M if i % 2 == c] for c in (0, 1)]


def turn(a, b, d, e, c):
    l = a | d | e
    r = b | d | e
    if c:
        return l, r << 1, (a | b | d) >> L, (a | b | e) << R
    return l >> 1, r, (a | b | d) >> R, (a | b | e) << L


def three(z, p, v, w):
    # Callers intersect the result with H sites. Intermediates have
    # opposite parity and are vacant, so neither step can reverse.
    return nb(nb(nb(z,p) & v,1-p) & w,p)


def bridge(z, p, v, w):
    return three(z, p, v, w) | (nb(z & edge[p], p) & edge[1 - p])


def interior(v,c):
    a,b,d,e=dirs(v,c)
    return (a & b) & (d & e)


def initial(p, pack, cut_limit=None):
    q=1-p
    he,ho,x,y=pack
    stat[66] += len(he)
    no=ho & nb(x,p)
    ne=he & nb(y,q)
    ue=he ^ ne
    uo=ho ^ no
    oi=interior(he | x,p)
    ei=interior(ho | y,q)
    re=ue & ~ei
    ro=uo & ~oi
    ue=np.where(pc(re)==5, ue ^ re, ue)
    nr0=nb(ro,q)
    m=ue & nr0 & nb(no,q)
    near=nb(m,p)
    nr=no & near
    arm=x & nb(nr,q)
    xo=no & ~oi
    ok=(pc(arm)>=2) & (pc(m)>=2) & (pc(ro & near)>=2) & ((arm & nb(xo,q))!=0)
    k=np.flatnonzero(ok)
    stat[67]+=len(k)
    if not len(k):
        return None
    he,ho,x,y,ne,no,ro,ue,re,xo,ei,nr0,nr,m = [z[k] for z in (he,ho,x,y,ne,no,ro,ue,re,xo,ei,nr0,nr,m)]
    uo=ho ^ no
    uo=np.where(pc(ro)==5, uo ^ ro, uo)
    xe=ne & ~ei
    re4 = re
    ro4 = ro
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
    # If both P are outside, R35 is adjacent to R32, and differs from R31.
    r35 = ro & (three(r32, p, o, e) | (nb(r32 & edge[p] & two(ro, q), p) & edge[q]))
    h85 = xo & bridge(r82, p, o, e)
    n36 = ne & nb(r35, q)
    a = ne & nr0
    b = no & nb(re4, p)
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
    ok &= (pc(le3) >= 4) & (pc(lo3) >= 3) & (pc(r82) >= 3) & (pc(le) >= 5)

    def covers(e, o):
        covered = ((x & ~(e | he)) == 0) & ((y & ~(o | ho)) == 0)
        return covered

    ok &= covers(z18 | z24 | z86 | z54, z7 | z37 | z43 | z57 | z97)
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
    re4 = re
    ro4 = ro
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
    ok &= covers(z18 | z24 | z54 | z86, z7 | z37 | z43 | z57 | z97)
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
    r9 = ro4 & nb(n8, p)
    r15 = ro4 & nb(m16, p)
    r89 = ro4 & nb(m88, p)
    r35 = r35 & nb(n36, p)
    r31 = ro4 & nb(r32, p)
    r26 = re4 & nb(n25, q)
    ok &= (pc(m16 | m88) >= 2) & (pc(r9 | r15 | r89 | r35 | r31) >= 5)
    ok &= (
        (pc(r15 | r89) >= 2)
        & (pc(r31 | r35) >= 2)
        & (pc(r9 | r15 | r89) >= 3)
        & (pc(r9 | r31 | r35) >= 3)
    )
    ok &= (pc(r32 | r26 | r82) >= 5) & (pc(r32 | r26) >= 2)
    l = np.flatnonzero(ok)
    stat[69] += len(l)
    ro4 = ro4[l]
    he, ho, x, y, re, ro, xe, xo, z97, z86, r9, r15, r89, r35, r26, r32, r82 = (
        z[l]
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
    r31 = ro4 & nb(r32, p)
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
    # Align the original pack and all narrower domains with the survivors.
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
        + [a[l[sel]] for a in weak]
        + [a[sel] for a in strong]
    )




def fast(D, p):
    ok = np.ones(len(D[6]), bool)
    # Real endpoints H26 and H31 are in the box and at most 5 apart.
    # The parity correction of any geodesic can be realized by backtracking.
    for start, end, k in ((26, 31, p), (31, 26, 1-p)):
        reach = D[start]
        for _ in range(5):
            reach = nb(reach, k) & box[1-k]
            k = 1-k
        D[end] = D[end] & reach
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
        for z in [[i for i in Q if i % 2 == j] for j in (0, 1)]:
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


ordinary = [(i, i & 1, min(abs(i - j) for j in M)) for i in range(5, 100) if i not in M]


def starting(p, data):
    pack = data[:4]
    D = [None] * 100
    roles, _ = dense_roles(p, pack)
    for c in (0, 1):
        for r, group in enumerate(GG[c]):
            for i in group:
                D[i] = roles[r][c]
        for i in Q:
            if i % 2 == c:
                D[i] = pack[c + 2]
    D[64] = D[76] = roles[4][0]
    for i, c, r in ordinary:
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


fast_data = []
fast_size = 0


def main_solve(p, data):
    global fast_size
    if data:
        fast_data.append(data)
        fast_size += len(data[0])
        if fast_size < 3072:
            return
    if not fast_size:
        return
    data = [np.concatenate(z) for z in zip(*fast_data)]
    assert fast_size == len(data[0])
    fast_size = 0
    fast_data.clear()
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
    log("48 contacts checked")


def drain(phase):
    main_solve(phase, None)
    collect(None, phase, 0)
    while length[1]:
        collect(None, phase, 1)
    assert not any(length) and not any(pending) and stat[8] == stat[72]
    # Full assignments are checked by exact_finish.


def dense_graph(w, height, phase, cap=22):
    """All nonempty-row K masks, 32 of each colour and exact cost cap."""
    assert phase == 0

    F = (1 << w) - 1
    V = np.arange(F + 1, dtype=np.int32)
    pop = pc(V).astype(np.int32)
    ev = pop[V & 0x555]
    size = pop
    x = V[:, None]
    y = V[None, :]
    left = (y << 1) & F
    d = pop[y & ~left] + pop[y & ~x]
    # Minimum suffix cost ignoring colours
    best = np.full((height + 1, len(V), 65), 60, np.int16)
    best[0, :, 0] = 0
    m = np.arange(65)[None, :] - size[:, None]
    for r in range(1, height + 1):
        B = best[r - 1, x, m].copy()
        B[m < 0] = 60
        if r == 1:
            B[0] = 60
        best[r] = np.min(d[:, :, None].astype(np.int16) + B[None, :, :], axis=1)

    def code(x, m, d, h):
        return ((x.astype(np.int64) * 128 + m) * 32 + d) * 64 + h

    current = np.array([code(np.int64(0), 64, cap, 32)])
    dag = []
    for r in range(height, 0, -1):
        h = (current & 63).astype(np.int32)
        budget = ((current >> 6) & 31).astype(np.int32)
        m = ((current >> 11) & 127).astype(np.int32)
        x = (current >> 18).astype(np.int32)
        v, u = np.unique(x * 4096 + m * 32 + budget, return_inverse=True)
        a = v >> 12
        z = (v >> 5) & 127
        mm = z[:, None] - size
        e = d[a] + best[r - 1, V, mm]
        ok = (mm >= 0) & (e <= (v & 31)[:, None])
        ok[:, 0] = False  # K is connected and spans the box.

        n = ok.sum(axis=1, dtype=np.int32)
        off = n.cumsum(dtype=np.int32) - n
        choices = np.nonzero(ok)[1].astype(np.int32)
        n = n[u]
        ii = []
        jj = []
        locs = n.cumsum()
        cuts = np.unique(
            np.r_[0, locs.searchsorted(np.arange(250000, locs[-1], 250000)), len(x)]
        )
        for s, e in zip(cuts, cuts[1:]):
            f, k = expand(n[s:e])
            f += int(s)
            y = choices[off[u[f]] + k]
            xx = x[f]
            nn = m[f] - pop[y]
            hh = nn - h[f] + ev[y]
            D = budget[f] - d[xx, y]
            area = (r - 1) * w
            ok = (
                (hh >= 0)
                & (nn >= hh)
                & (hh <= (area + 1) // 2)
                & (nn - hh <= area // 2)
            )
            ii.append(f[ok])
            jj.append(code(y[ok], nn[ok], D[ok], hh[ok]))
        del x, m, budget, h, locs, u, off, choices, n, mm, current
        assert sum(map(len, jj)) < 2**31
        zs = np.concatenate(jj)
        del jj
        perm = np.argsort(zs, kind="stable").astype(np.int32)
        zs = zs[perm]
        split = np.r_[True, zs[1:] != zs[:-1]]
        current = zs[split]
        child = np.empty(len(perm), np.int32)
        child[perm] = split.cumsum(dtype=np.int32) - 1
        del perm, split, zs
        dag.append((np.concatenate(ii), child, (current >> 18).astype(np.int32)))
        del ii, child
    result = []
    ids = np.where(((current >> 6) & 31) == 0, 0, -1).astype(np.int32)
    p = np.ones(1, np.int64)
    while dag:
        src, dest, y = dag.pop()
        ok = ids[dest] >= 0
        src = src[ok]
        a = y[dest[ok]]
        dest = ids[dest[ok]]
        size = len(dag[-1][2]) if dag else 1
        degree = np.bincount(src, minlength=size).astype(np.int32)
        ids = np.full(size, -1, np.int32)
        ids[degree > 0] = np.arange((degree > 0).sum())
        dd = degree[degree > 0]
        if not dag:
            assert len(dd) == 1
        start = dd.cumsum(dtype=np.int32) - dd
        assert int(p.max()) < 2**54
        p = np.add.reduceat(p[dest], start)
        result.append((start, dd, dest, a))
    return result[::-1], p


@lru_cache(None)
def pairs_of_indices(n, k):
    return np.array(list(combinations(range(n), k)), dtype=np.intp).T


def select(mask, need):
    sizes = pc(mask)
    assert sizes.min() >= need
    ix = []
    values = []
    for n in range(need, int(sizes.max()) + 1):
        i = np.flatnonzero(sizes == n).astype(np.int32)
        if not len(i):
            continue
        x = mask[i]
        if n == need:
            ix.append(i)
            values.append(x)
            continue
        k = min(n - need, need)
        terms = pairs_of_indices(n, k)
        ix.append(np.tile(i, terms.shape[1]))
        y = x.copy()
        bits = np.empty((n, len(i)), U)
        for j in range(n):
            bits[j] = y & -y
            y ^= bits[j]
        q = bits[terms[0]]
        for z in terms[1:]:
            q |= bits[z]
        if k != need:
            q ^= x
        values.append(q.ravel())
    return np.concatenate(ix), np.concatenate(values)


ready = [[], []]
sizes = [0, 0]


def enqueue(p, pack):
    assert len(set(map(len, pack))) == 1
    ready[p].append(pack)
    sizes[p] += len(pack[0])
    if sizes[p] >= 1000000:
        flush(p)


def flush(p):
    if not ready[p]:
        return
    arrays = [np.concatenate(x) for x in zip(*ready[p])]
    ready[p].clear()
    assert len(arrays) == 4 and len(arrays[0]) == sizes[p]
    sizes[p] = 0
    for off in range(0, len(arrays[0]), 49152):
        data = initial(p, [z[off : off + 49152] for z in arrays], None)
        if data and len(data[0]):
            main_solve(p, data)
    drain(p)


def bits1(mask):
    src = []
    bits = []
    while 1:
        z = np.flatnonzero(mask)
        if not len(z):
            break
        src.append(z)
        bits.append(mask[z] & -mask[z])
        mask = mask & (mask - U(1))
    if not src:
        return np.empty(0, np.int32), np.empty(0, U)
    return np.concatenate(src), np.concatenate(bits)


def single(K):
    I = []
    M = []
    L0 = []
    J = []
    for c, x in enumerate(K):
        z = K[1 - c]
        g, j = deg(z, 1 - c)
        I.append(x & j)
        M.append(x & g & ~j)
        L0.append(x & two(z, 1 - c) & ~g)
        J.append(pc(I[-1] & (x << L) & (x >> L) & (x << R) & (x >> R)))
    M[0] &= nb(M[1],1)
    M[1] &= nb(M[0],0)
    T = [two(I[t],t) for t in (0,1)]
    V = [nb(I[t],t) for t in (0,1)]
    h = len(K[0])
    masks = [np.concatenate((M[1-t]&T[t],M[1-t]&V[t],M[1-t])) for t in (0,1)]
    nums = [0]*5
    for c in (0,1):
        d=1-c
        pick = np.flatnonzero((pc(L0[c])>=3) & (pc(L0[d])>=4) & (J[c]<=14) & (J[d]<=15) & (M[c]!=0))
        if not len(pick):
            continue
        i,v=select(L0[d][pick],4)
        a=pick[i]
        f=nb(v,d)&K[c][a]
        w=L0[c][a]&~f
        na=pc(I[c][a]&~f)
        Y = masks[c][a + h*np.clip(15-na.astype(np.intp),0,2)] & ~nb(f,c)
        k=np.flatnonzero((pc(w)>=3) & (pc(f)==8) & (na<=15) & (Y!=0))
        nums[0]+=len(k)
        if not len(k):
            continue
        i,u=select(w[k],3)
        r=k[i]
        a=a[r]
        b=nb(u,c)&K[d][a]
        nn=pc(I[d][a]&~b)
        Y = Y[r]
        X = masks[d][a + h*np.clip(16-nn.astype(np.intp),0,2)] & ~nb(b,d) & nb(Y,d)
        k=np.flatnonzero((pc(b)==6) & (nn<=16) & (X!=0))
        nums[1]+=len(k)
        if not len(k):
            continue
        i,x=bits1(X[k])
        k=k[i]
        cells=Y[k]&nb(x,c)
        i,y=bits1(cells)
        nums[2]+=len(k)
        k=k[i]
        g=a[k]
        nums[3]+=len(k)
        nums[4]+=len(k)
        e = u[k]|x[i]
        o = v[r[k]]|y
        enqueue(c,[K[c][g]^e,K[d][g]^o,e,o])
    return nums


def boards(w, cap):
    init(w, 19 - w)
    g, n = dense_graph(w, 19 - w, 0, cap)
    col = [
        [
            U(sum(1 << ((x + y * S) // 2) for y in range(19 - w) if (x + y) % 2 == j))
            for j in (0, 1)
        ]
        for x in (0, w - 1)
    ]
    total = 0
    for a, b in layouts(w, g, 0, True):
        k = np.flatnonzero(
            (((a & col[0][0]) | (b & col[0][1])) != 0)
            & (((a & col[1][0]) | (b & col[1][1])) != 0)
        )
        size = len(k)
        total += size
        if len(k):
            yield np.array([a[k], b[k]])
    assert (total,int(n[0])) == {21:(186108272,801857567),22:(1624918725,6818159694)}[cap]
    log("p(K)", cap, w, "raw", int(n[0]), "tight", total)


def hole_free(a, b):
    # Count occupied unit squares, then reject isolated vacancies.
    faces = pc(a & b & (b >> 5) & (a >> 6)) + pc(b & (a >> 1) & (a >> 6) & (b >> 6))
    missing = (b & (b << 1) & (b << 6) & (b >> 5) & ~a) | (
               a & (a >> 1) & (a << 5) & (a >> 6) & ~b)
    return (faces == 44) & (missing == 0)


def verify():
    stat[:] = 0
    counts = np.zeros(5, np.int64)
    processed = 0
    step = 6144
    for block in boards(8, 21):
        use = block[:,hole_free(*block)].copy()
        for j in range(0,use.shape[1],step):
            counts += single(use[:,j:j+step])
        if (processed + use.shape[1])//5000000 > processed//5000000:
            log("progress", processed + use.shape[1], counts.tolist())
        processed += use.shape[1]
    assert processed == 150634605
    for p in (0,1):
        flush(p)
    assert not any(sizes) and not any(ready) and not any(length) and not any(pending)
    assert not fast_size and not fast_data
    assert stat[8] == stat[72] and stat[66] == counts[-1]
    log("single",8,49,counts.tolist(),stat[66:73].tolist(),stat[:10].tolist())


def hole_free22(a,b):
    fa=a & b & (b>>5) & (a>>6)
    fb=b & (a>>1) & (a>>6) & (b>>6)
    ma,ia=deg(b,1)
    mb,ib=deg(a,0)
    return (pc(fa)+pc(fb)==43)&(((ia&~a)|(ib&~b)|(ma&~a&nb(mb&~b,1)))==0)

def all_low(K):
    a,b=K
    G,H=deg(b,1)
    M,N=deg(a,0)
    L0=a & two(b,1) & ~G
    L1=b & two(a,0) & ~M
    I0=a&H
    I1=b&N
    J0=pc(I0 & (a>>L) & (a>>R) & (a<<L) & (a<<R))
    J1=pc(I1 & (b>>L) & (b>>R) & (b<<L) & (b<<R))
    t0,t1=pc(L0),pc(L1)
    nums=np.zeros(5,np.int64)
    for c,X,Y,A,B,n,m,j,l in (
        (0,L0,L1,I0,I1,t0,t1,J0,J1),
        (1,L1,L0,I1,I0,t1,t0,J1,J0)):
        d=1-c
        pick=np.flatnonzero((n>=4)&(m>=5)&(j<=13)&(l<=14))
        nums[0]+=len(pick)
        if not len(pick):
            continue
        i,y=select(Y[pick],5)
        r=pick[i]
        p=nb(y,d)&K[c][r]
        choices=X[r]&~p
        z=np.flatnonzero((pc(choices)>=4)&(pc(p)==10)&(pc(A[r]&~p)<=13))
        nums[1]+=len(z)
        if not len(z):
            continue
        i,x=select(choices[z],4)
        k=z[i]
        a=r[k]
        q=nb(x,c)&K[d][a]
        nums[2]+=len(x)
        o=np.flatnonzero((pc(q)==8)&(pc(B[a]&~q)<=14))
        if len(o):
            x,y=x[o],y[k[o]]
            nums[4]+=len(o)
            enqueue(c,[K[c][a[o]]^x,K[d][a[o]]^y,x,y])
    return nums


def verify22():
    stat[:] = 0
    counts = np.zeros(5, np.int64)
    processed = 0
    step = 16384
    for block in boards(8, 22):
        use = block[:,hole_free22(*block)].copy()
        for j in range(0,use.shape[1],step):
            counts += all_low(use[:,j:j+step])
        if (processed + use.shape[1])//25000000 > processed//25000000:
            log("progress", processed + use.shape[1], counts.tolist())
        processed += use.shape[1]
    assert processed == 1013274142
    for p in (0,1):
        flush(p)
    assert not any(sizes) and not any(ready) and not any(length) and not any(pending)
    assert not fast_size and not fast_data
    assert stat[8] == stat[72] and stat[66] == counts[-1]
    log("low",8,49,counts.tolist(),stat[66:73].tolist(),stat[:10].tolist())



if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["21"], ["22"]):
        raise ValueError("use 21 or 22")
    controls()
    if sys.argv[1:] == ["22"]:
        verify22()
        log("PASS partial S100a. C<=48 in 8x11 with hole-free K and p(K)=22.")
    else:
        verify()
        log("PASS partial S100a. C<=48 in 8x11 with hole-free K, p(K)=21 and one Q-Q edge.")
