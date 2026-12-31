"""Check each fully assigned set of marks from a transcript using sets of coordinates."""
from itertools import combinations
from pathlib import Path
import ast
import re
from collections import Counter

SEQ = "PPPPPPHPHHPPPPPHHHPHHHHHPHHPPPPHHPPHHPHHHHHPHHHHHHHHHHPHHPHHHHHHHPPPPPPPPPPPHHHHHHHPPHPHHHPPPPPPHPHH"
H = [i for i, a in enumerate(SEQ) if a == "H"]
Q = [i for i in range(1, 99) if SEQ[i - 1:i + 2] == "HPH"]
K = sorted(H + Q)
assert len(K) == 64

def dist(x, y):
    return abs(x[0]-y[0]) + abs(x[1]-y[1])

def failures(encoded):
    loc = dict(zip(K, ((z % 16, z // 16) for z in bytes.fromhex(encoded)), strict=True))
    fixed = set(loc.values())
    assert len(fixed) == len(K)
    assert all(dist(loc[i],loc[i+1]) == 1 for i in K if i+1 in loc)
    assert len({(i+x+y)%2 for i,(x,y) in loc.items()}) == 1
    assert sum(dist(loc[a], loc[b]) == 1 and a + 1 < b for a, b in combinations(H, 2)) == 49
    bad = tuple((a,b,dist(loc[a],loc[b])) for a, b in zip(K,K[1:]) if dist(loc[a],loc[b]) > b-a)
    if bad:
        return "distance " + ", ".join(f"{a}–{b} ({d} > {b-a})" for a,b,d in bad)

    def options(a, b):
        target = loc.get(b)
        def walk(x, y, left, used):
            if target is not None and dist((x,y), target) > left:
                return
            if left == 1:
                if target is None or dist((x,y), target) == 1:
                    yield used
                return
            for step in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if step not in fixed and step not in used:
                    yield from walk(*step, left-1, used.union([step]))
        return set(walk(*loc[a], abs(b-a), frozenset()))

    gaps = sorted([(a,b) for a,b in zip(K,K[1:]) if b > a+1] + [(K[0],-1)],
                  key=lambda g: abs(g[0]-g[1]))
    choices = []
    empty = []
    for a,b in gaps:
        used_sets = options(a,b)
        if not used_sets:
            empty.append(f"{a}–{b}")
        choices.append((len(used_sets), (a,b), used_sets))
    if empty:
        return "no individual route " + ", ".join(empty)
    choices.sort()

    def compatible(groups, used):
        return not groups or any(compatible(groups[1:], used | new)
                                 for new in groups[0][2] if new.isdisjoint(used))

    for size in range(2, len(choices)+1):
        for group in combinations(choices, size):
            if not compatible(group, set()):
                return "incompatible " + " ".join(f"{a}–{b}" for _,(a,b),_ in group)
    raise AssertionError("surviving walk")


from collections import deque
def shortest(a,b,marked):
    # Any route can be clamped to the occupied rectangle enlarged by one.
    # This never introduces a marked site. Delete stationary steps and loops.
    xmin, ymin = [min(u)-1 for u in zip(*marked)]
    xmax, ymax = [max(u)+1 for u in zip(*marked)]
    seen = set(marked)
    q = deque([(a, 0)])
    while q:
        (x,y),d = q.popleft()
        for z in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
            if z == b:
                return d+1
            i,j = z
            if xmin<=i<=xmax and ymin<=j<=ymax and z not in seen:
                seen.add(z)
                q.append((z,d+1))
    return None

def analyze(path):
    rows = []
    for line in path.read_text().splitlines():
        if not line.startswith("assignment "):
            continue
        code=line.split()[2]
        loc=dict(zip(K,((i%16,i//16) for i in bytes.fromhex(code)),strict=True))
        marked = set(loc.values())
        failures_here = []
        for a,b in zip(K,K[1:]):
            if b==a+1:
                continue
            d=shortest(loc[a],loc[b],marked)
            if d is None or d>b-a:
                failures_here.append((a,b,dist(loc[a],loc[b]),d))
        rows.append((code,tuple(failures_here)))
    return rows

def verify_assignment(code,phase,cap):
    loc=dict(zip(K,((z%16,z//16) for z in bytes.fromhex(code)),strict=True))
    assert all((x+y+i)%2 == phase for i,(x,y) in loc.items())
    assert {p[0] for p in loc.values()} == set(range(8))
    assert {p[1] for p in loc.values()} == set(range(11))
    assert 128-sum(dist(x,y)==1 for x,y in combinations(loc.values(),2))==cap
    assert sum(dist(loc[i],loc[j])==1 for i,j in combinations(Q,2))==22-cap
    for q in Q:
        assert {j for j in H if dist(loc[q],loc[j])==1}=={q-1,q+1}
    # Two flood fills, including a connected exterior frame.
    def connected(S):
        todo=[S.pop()]
        while todo:
            x,y=todo.pop()
            add={(x+1,y),(x-1,y),(x,y-1),(x,y+1)}&S
            S-=add
            todo.extend(add)
        return not S
    frame={(x,y) for x in range(-1,9) for y in range(-1,12)}
    assert connected(set(loc.values())) and connected(frame-set(loc.values()))
    return failures(code)

def verify(cap,path):
    text=path.read_text().splitlines()
    assert text[-1].startswith("PASS partial S100a. C<=48 in 8x11")
    head="single" if cap==21 else "low"
    [row]=[x for x in text if x.startswith(f"{head} 8 49 ")]
    x,y,z=[ast.literal_eval(q) for q in re.findall(r"\[[^]]*\]",row)]
    assert x[4]==y[0] and y[-1]==z[8]
    assert all(u>=v for u,v in zip(y,y[1:]))
    raw,n={21:(801857567,186108272),22:(6818159694,1624918725)}[cap]
    assert sum(a.startswith(f"p(K) {cap} 8 raw {raw} tight {n} CPU ") for a in text)==1
    phases=[int(a.split()[1]) for a in text if a.startswith("assignment ")]
    assert len(phases)==z[5]
    print(cap,"masks",x[-1],"initial",z[8],"descendants",z[9],
          "complete",z[5],"repeated sites",z[6])
    records=[]
    for i,(phase,(code,blocks)) in enumerate(zip(phases,analyze(path),strict=True),1):
        reason=verify_assignment(code,phase,cap)
        print(cap,i,reason,blocks)
        name=f"{cap}\t{i}\t{phase}\t{reason}\t"
        records.append(name+", ".join(f"{a}–{b} ({b-a}/{d}/{s if s is not None else 'unreachable'})" for a,b,d,s in blocks))
    return (x[-1],z[8],z[9],z[5]),records


def check():
    rows=["Half-perimeter\tAssignment\tPhase\tIndependent obstruction\tGaps (budget/direct/shortest)"]
    counts={}
    for cap in (21,22):
        counts[cap],detail=verify(cap,Path(f"proof{cap}.out"))
        rows.extend(detail)
    return counts,"\n".join(rows)+"\n"

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    _,tsv=check()
    assert Path("obstructions.tsv").read_text()==tsv
    print("PASS assignment and route checks")
