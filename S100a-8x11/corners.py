"""Supplementary sample check of the component equations at p(K) = 21."""
import numpy as np
from unittest.mock import patch
import proof as v

pc=np.bitwise_count
tally=np.zeros(27,np.int64)
totals=np.zeros(4,np.int64)

def cell(a,b):
    return ((a,b,b>>5,a>>6),(b,a>>1,a>>6,b>>6))

def components(p,pack):
    h,l,x,y=pack
    body=cell(*[h,l][::1-2*p])
    qs=cell(*[x,y][::1-2*p])
    F=0
    shared=0
    W=0
    for H,Q in zip(body,qs):
        a,b,c,d=H
        s,t,m,n=Q
        F=F+pc(a&b&c&d)
        shared=shared+pc((s|n)&(t|m)&(a|s)&(b|t)&(c|m)&(d|n))
        W=W+pc((a&b&c&~(d|n))|(a&b&d&~(c|m))|(a&c&d&~(b|t))|(b&c&d&~(a|s)))
    k=F.astype(np.int32)-33
    I=T=s=0
    for j,z in enumerate([h,l]):
        a,b,c,d=v.dirs([l,h][j],1-p^j)
        T=T+pc(z&(((a&b)&~(c|d))|((c&d)&~(a|b))))
        I=I+pc(z&a&b&c&d)
        s=s+pc(z&~(a|b|c|d))
    assert np.all(I<=27)
    assert np.all(27-I+T+W == 5-3*k+shared+s)
    assert np.all((1<=k)&(k<=2))
    assert np.all((1<=shared)&(shared<=2))
    assert np.all((k==1)|(I>=26))
    assert np.all((shared==1)|((k==2)&(s==0)))
    assert np.all(s<=1)
    assert np.all((k!=1)|((s==0)&(shared==1)))
    tally[:] += np.bincount(9*k+3*shared+s,minlength=27)
    totals[:] += [len(h),int((I==27).sum()),int((I==26).sum()),int((W==0).sum())]

def sample():
    start=0
    masks=[]
    for K in v.boards(8,21):
        group=K[:,(101-start)%149::149]
        start+=K.shape[1]
        masks.append(group[:,v.hole_free(*group)])
    return np.hstack(masks)

if __name__=="__main__":
    K=sample()
    print("K boards sampled",K.shape[1],flush=True)
    with patch.object(v,"enqueue",side_effect=components):
        for i in range(0,K.shape[1],8192):
            v.single(K[:,i:i+8192])
    print("H/Q masks, I=27, I=26, W=0", *totals)
    for j,n in enumerate(tally):
        if n:
            print("k,q,s,total",j//9,j//3%3,j%3,n)
    assert K.shape[1]==1011016 and totals[0]==8570581
    print("PASS sampled component equations")
