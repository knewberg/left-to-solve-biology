"""Supplementary S100a checks for geometry, Q placement and positive controls."""

from collections import Counter
from itertools import combinations, product
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
from random import Random
import numpy as np
import proof as v


def nb(z):
    x, y = z
    return {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)}


def coords(z, w, h):
    return {
        (x, y)
        for x, y in product(range(w), range(h))
        if int(z[(x + y) % 2]) & (1 << ((x + y * v.S) // 2))
    }


def word(s, c):
    return sum(1 << ((x + y * v.S) // 2) for x, y in s if (x + y) % 2 == c)


# These lower-contact walks have tight 8 x 11 H boxes and one M-M pair.
# Q54 and Q57 face one another. Chain and placement checks on them
# do not invoke the geometry or target-perimeter restrictions.
CONTROLS = [
    "DRRRRDLDRRRRRDLLDDLUULDLDDLLDRRDLDRDDRURDRRULULLUURRRDDRURDRDDLULDDRRRUUUULULULURRULURULURULULDDLLL",
    "URDRRULUULUUURRRUULDLUUURRURRRDLLDRDDDLDLLLDRDDRUURRURDRUURUULLURRRRDDDLDDLDLLLLDRDRDLLULDDRRRRUURD",
    "URUURUUUULUUUURRURRRRRDRDLDLUULLLDDLLDRRRURDRDLLLLDRDRDRUURRRUUURRRRDDLDDLLLDLLDRDDLULLULDDLDLUURUU",
    "RURDRRULULURRRDRRDLDLDLLDDDLDDRURDDLDRRRULUUUULURRURDDDRUUUURRUURRDRDRDDLLLLDDDLDRRDLDLULDDDLUUUURU",
]


LOW_CONTROLS = ['LDDLLDDLDRRRDLLLDLUULDLDLLDDLUUUUUUUURDRDDLDDRURUUURDRUURRUULURURUULULLLDRDDLLLLLDDDRURDDRRULUURDRD', 'DDLLLDRDRURDRDLLDLULULULLLLDRRDLDDRURDRRDDLDLDLDRRURURURURDDDLDRRDDRRDLLLUULLULDLLDLULUUULLLURRRRUL']


def positives(cap):
    examples = CONTROLS if cap==21 else LOW_CONTROLS
    for source, xyz in product(range(len(examples)), ("UDRL","DURL","UDLR","DULR")):
        steps = examples[source].translate(str.maketrans("UDRL",xyz))
        z = [0j]
        for a in steps:
            z.append(z[-1] + v.STEP[a])
        assert len(z) == len(set(z)) == 100
        z = [
            u - min(z[i].real for i in v.H) - 1j * min(z[i].imag for i in v.H)
            for u in z
        ]
        w, h = 8, 11
        p = int(z[0].real + z[0].imag) % 2
        f = {i: (int(u.real), int(u.imag)) for i, u in enumerate(z)}
        hs = {f[i] for i in v.H}
        assert all(0 <= x < w and 0 <= y < h for x, y in hs)
        score = sum(len(nb(x) & hs) for x in hs) // 2 - 39
        assert score == ((26,34,26,27) if cap==21 else (27,30))[source]
        v.init(w, h)

        def group(t):
            return np.array([sum(1 << (((x + v.S * y) // 2) % 64) for x, y in t)], v.U)

        parts = []
        for piece in [hs, {f[i] for i in v.Q}]:
            parts.extend(
                group(s for s in piece if (sum(s) + p) % 2 == c) for c in (0, 1)
            )
        Q = {f[i] for i in v.Q}
        K = hs | Q
        if cap==21:
            assert sorted(len(nb(x) & K) for x in Q) == [2] * 7 + [3] * 2
            assert sum(len(nb(x) & Q) for x in Q) == 2
            assert f[54] in nb(f[57]) and connected(K)
        else:
            assert all(len(nb(x)&K)==2 for x in Q)
        assert sum(len(nb(x) - K) for x in K) > 2*cap
        assert {x for x, y in K} == set(range(w))
        assert {y for x, y in K} == set(range(h))
        assert all(len(nb(x) & hs)==2 for x in Q)
        words = np.stack([group(x for x in K if sum(x) % 2 == c) for c in (0, 1)])
        found = 0

        def capture(phase, pack):
            nonlocal found
            if phase == p:
                found += int(
                    np.count_nonzero(
                        (pack[2] == parts[2][0]) & (pack[3] == parts[3][0])
                    )
                )

        with patch.object(v, "enqueue", side_effect=capture):
            (v.single if cap==21 else v.all_low)(words)
        assert found == 1
        result = v.initial(p, parts)
        assert result is not None and len(result[0])
        D = v.starting(p, result)
        assert v.fast(D, p)
        for _ in range(3):
            ok = np.ones(1, bool)
            v.sweep(D, p, 5, 99, ok)
            v.sweep(D, p, 99, 5, ok)
            v.check(D, p, v.ids, ok)
            assert ok.all()
            assert all((group([f[i]])[0] & D[i][0]) for i in range(5, 100))
        for i in v.M:
            D[i] = group([f[i]])
        try:
            with redirect_stdout(StringIO()):
                v.solve(D, p, v.ids)
        except AssertionError as error:
            assert error.args[0][0] == "unresolved full walk"
        else:
            raise AssertionError("known assignment lost")
        print("Control survived", source, xyz, "phase", p, "contacts", score)
    v.stat[:] = 0


def connected(sites):
    if not sites:
        return False
    remaining = set(sites)
    stack = [remaining.pop()]
    while stack:
        nxt = nb(stack.pop()) & remaining
        remaining -= nxt
        stack.extend(nxt)
    return not remaining


def reference(K,cap):
    # Enumerate an adjacent pair in ordinary coordinates first. Seven
    # additional degree-two Q are needed. The two H arms of every Q are
    # then fixed, leaving only the U-capacity check on interior sites.
    adj = {z: nb(z) & K for z in K}
    low, high, inside = [{z for z in K if len(adj[z]) == d} for d in (2, 3, 4)]
    even = {z for z in K if sum(z) % 2 == 0}
    result = set()
    if cap == 22:
        for group in combinations(low,9):
            Q=set(group)
            p=len(Q & even)-4
            if p not in (0,1):
                continue
            arms=set.union(*(adj[z] for z in Q))
            if len(arms)!=18 or arms & Q:
                continue
            free=inside-arms
            if len(free & even)<=13+p and len(free-even)<=14-p:
                result.add((p,word(Q,p),word(Q,1-p)))
        return result
    for a in high:
        for b in high & adj[a]:
            if a >= b:
                continue
            pair = {a,b}
            fixed = (adj[a] | adj[b]) - pair
            assert len(fixed) == 4
            choices = [z for z in low if not adj[z] & (pair | fixed)]
            for group in combinations(choices,7):
                Q = pair.union(group)
                p = len(Q & even) - 4
                if p not in (0,1):
                    continue
                arms = fixed.union(*(adj[z] for z in group))
                if arms & Q or len(arms) != 18:
                    continue
                free = inside - arms
                if len(free & even) > 13+p or len(free - even) > 14-p:
                    continue
                result.add((p,word(Q,p),word(Q,1-p)))
    return result


def test_masks(Z,cap):
    w,h=8,11
    v.init(w,h)
    outside = set(product(range(-1,w+1),range(-1,h+1)))
    want = Counter()
    phase = [0,0]
    for z in Z.T:
        K = coords(z,w,h)
        assert len(K)==64 and sum(len(nb(a) - K) for a in K)==2*cap
        assert all(sum(1 for s in K if sum(s)%2==p)==32 for p in (0,1))
        assert {x for x,y in K}==set(range(w)) and {y for x,y in K}==set(range(h))
        assert connected(K) and connected(outside-K)
        for p, q0, q1 in reference(K,cap):
            h0,h1 = int(z[p]) ^ q0, int(z[1-p]) ^ q1
            want[(p,h0,h1,q0,q1)] += 1
            phase[p] += 1
    got=Counter()
    def capture(p,pack):
        assert p in (0,1) and len(pack)==4
        got.update((p,int(a),int(b),int(c),int(d)) for a,b,c,d in zip(*pack, strict=True))
    with patch.object(v,"enqueue",side_effect=capture):
        n=(v.single if cap==21 else v.all_low)(Z)[-1]
    assert n==sum(got.values())
    assert min(phase)>0
    assert got==want,(n,len(want),len(want-got),len(got-want))
    print("Sampled boards", Z.shape[1], "placements", n, "by phase", phase, flush=True)


def sample(cap):
    """Draw deterministic random whole paths directly from the row graph.

    At each state the outgoing edges represent adjacent intervals with
    length equal to the number of suffix paths from their child. This
    checks geometries before the proof's symmetry and joining routines.
    """
    rng = Random(cap*1000+811)
    w,h=8,11
    v.init(w,h)
    graph,n=v.dense_graph(w,h,0,cap)
    weights=[np.ones(1,dtype=np.int64)]
    for start,degree,target,row in graph[::-1]:
        weights.append(np.add.reduceat(weights[-1][target],start))
    assert weights[-1][0]==n[0]=={21:801857567,22:6818159694}[cap]
    outside=set(product(range(-1,w+1),range(-1,h+1)))
    cases = Counter()
    selected=[]
    for rank in rng.sample(range(int(n[0])),4096):
        node=0
        K=set()
        for y,(start,degree,target,row) in enumerate(graph):
            for i in range(start[node],start[node]+degree[node]):
                child=target[i]
                count=int(weights[h-1-y][child])
                if rank<count:
                    node=child
                    K.update((x,y) for x in range(w) if int(row[i]) >> x & 1)
                    break
                rank-=count
            else:
                raise AssertionError("missing path")
        assert rank==node==0
        if {x for x,y in K}!=set(range(w)):
            cases["empty columns"]+=1
            continue
        inside=connected(K)
        clear=connected(outside-K)
        cases["connected" if inside else "disconnected", "clear" if clear else "hole"]+=1
        selected.append((word(K,0),word(K,1),inside and clear))
    Z=np.array([z[:2] for z in selected],v.U).T.copy()
    keep=(v.hole_free if cap==21 else v.hole_free22)(*Z)
    assert np.array_equal(keep,[z[2] for z in selected])
    print("Raw path sample",dict(cases),flush=True)
    test_masks(Z[:,keep],cap)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    v.controls()
    for cap in (21,22):
        positives(cap)
        sample(cap)
    print("PASS supplementary checks")
