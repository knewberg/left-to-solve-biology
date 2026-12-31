"""Compare M–M-first enumeration against the low-first implementation.
Run from the directory containing proof.py, with assertions enabled.
"""
from functools import lru_cache
from itertools import combinations
from unittest.mock import patch
from pathlib import Path
import hashlib
import numpy as np
import proof

pc = np.bitwise_count
U = np.uint64


def directions(v, c):
    if c:
        return v, v << 1, v >> 5, v << 6
    return v, v >> 1, v >> 6, v << 5


def near(v, c):
    a,b,d,e = directions(v,c)
    return a|b|d|e


def degrees(x,c):
    a,b,d,e=directions(x,c)
    z=a&b
    w=d&e
    # Binary addition of the two pairs of neighbour bits.
    carry=(a^b)&(d^e)
    odd=(a^b)^(d^e)
    four=z&w
    at_least_two=z|w|carry
    return at_least_two & ~odd & ~four, odd & at_least_two, four


def unpack(v):
    index=[]
    values=[]
    while True:
        i=np.flatnonzero(v)
        if not len(i):
            break
        index.append(i)
        bit=v[i]&-v[i]
        values.append(bit)
        v[i]^=bit
    if not index:
        return np.empty(0,np.intp),np.empty(0,U)
    return np.concatenate(index),np.concatenate(values)


@lru_cache(None)
def terms(n,k):
    return np.array(list(combinations(range(n),k)),np.intp)


def subsets(v,k):
    size=pc(v)
    indices=[]
    masks=[]
    for n in range(k,int(size.max(initial=0))+1):
        ii=np.flatnonzero(size==n)
        if not len(ii): continue
        rows=v[ii]
        bits=[]
        for j in range(n):
            bit=rows&-rows
            bits.append(bit)
            rows ^= bit
        t=terms(n,k)
        result=np.bitwise_or.reduce(np.asarray(bits)[t],axis=1)
        indices.append(np.tile(ii,len(t)))
        masks.append(result.ravel())
    if not indices:
        return np.empty(0,np.intp),np.empty(0,U)
    return np.concatenate(indices),np.concatenate(masks)


def high_first(K):
    L,M,I=[],[],[]
    for c,x in enumerate(K):
        l,m,i=degrees(K[1-c],1-c)
        L.append(l&x)
        M.append(m&x)
        I.append(i&x)
    # Place the high pair on opposite colours. No prior centre filter.
    allowed=((pc(L[0])>=3)&(pc(L[1])>=3)&(pc(L[0])+pc(L[1])>=7))
    idx,x=unpack((M[0]&near(M[1],1))*allowed)
    j,y=unpack(M[1][idx]&near(x,0))
    idx,x=idx[j],x[j]
    a,b=K[0][idx],K[1][idx]
    # The pair forces all four of its external arms.
    f=near(y,1)&a&~x
    g=near(x,0)&b&~y
    assert np.all(pc(f)==2) and np.all(pc(g)==2)
    l=L[0][idx]&~(f|near(g,1))
    r=L[1][idx]&~(g|near(f,0))
    A=I[0][idx]&~f
    B=I[1][idx]&~g
    for p in (0,1):
        if p:
            l,r=r,l
            x,y=y,x
            a,b=b,a
            A,B=B,A
        d=1-p
        # The odd low sites have eight distinct pins in chain-even colour.
        k=np.flatnonzero((pc(l)>=3)&(pc(r)>=4))
        i,v=subsets(r[k],4)
        h=k[i]
        F=near(v,d)&a[h]
        w=l[h]&~F
        keep=np.flatnonzero((pc(w)>=3)&(pc(F)==8)&(pc(A[h]&~F)<=13))
        i,u=subsets(w[keep],3)
        j=keep[i]
        t=h[j]
        G=near(u,p)&b[t]
        keep=np.flatnonzero((pc(G)==6)&(pc(B[t]&~G)<=14))
        if not len(keep):continue
        t=t[keep]
        e=x[t]|u[keep]
        o=y[t]|v[j[keep]]
        proof.enqueue(p,[a[t]^e,b[t]^o,e,o])


def collect(fn,group):
    saved=[[],[]]
    def stash(p,pack):
        saved[p].append(np.array(pack))
    with patch.object(proof,"enqueue",new=stash):
        fn(group)
    masks=[]
    for parts in saved:
        if not parts:
            masks.append(np.empty((4,0),U))
            continue
        z=np.hstack(parts)
        masks.append(z[:,np.lexsort(z)])
    return masks


def compare(K):
    n=0
    for j in range(0,len(K[0]),2048):
        group=K[:,j:j+2048]
        ref=collect(high_first,group)
        got=collect(proof.single,group)
        for a,b in zip(ref,got):
            assert np.array_equal(a,b)
            n+=a.shape[1]
    print("PASS M-M-first comparison",len(K[0]),"boards",n,"placements")


if __name__=="__main__":
    print("Verifier SHA-256",hashlib.sha256(Path(proof.__file__).read_bytes()).hexdigest())
    saved=[]
    n=0
    for block in proof.boards(8,21):
        saved.append(block[:,(-n)%127::127].copy())
        n+=block.shape[1]
    K=np.hstack(saved)
    assert n==186108272 and K.shape==(2,1465420)
    compare(K[:,proof.hole_free(*K)])
