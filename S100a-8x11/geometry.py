"""Independent run-graph border transfer on occupied rows for S100a at 8×11, p(K)=21."""
from functools import cache
import numpy as np

def row_counts(w,h):
    assert (w,h)==(8,11)
    full=(1<<w)-1
    masks=[[] for _ in range(3)]
    runs={}
    for x in range(1,full+1):
        out=[]
        low=0
        while low<w:
            if x>>low & 1:
                high=low+1
                while high<w and x>>high & 1:
                    high+=1
                out.append((1<<high)-(1<<low))
                low=high
            low+=1
        if len(out)>3:
            continue
        runs[x]=tuple(out)
        masks[len(out)-1].append((x,x.bit_count(),(x&0x55).bit_count()))
    def join(old,new):
        # Components of the partial layout are represented by their last-row masks.
        # A component that stops can never rejoin a future row.
        frontier=list(runs[new])
        for z in old:
            q=0
            rem=[]
            for x in frontier:
                if x&z:
                    q|=x
                else:
                    rem.append(x)
            if not q:
                return ()
            frontier=rem+[q]
        return tuple(sorted(frontier))
    @cache
    def steps(old,closed,forbid,r,s):
        prev=sum(old)
        out=[]
        for dr in range(r+1):
            for x,n,m in masks[dr]:
                if x&forbid:
                    continue # creates a four-sided missing cell
                ds=(x&closed).bit_count()
                if ds>s:
                    continue
                frontier=join(old,x)
                if not frontier:
                    continue
                f=(x<<1)&(x>>1)&~x&prev
                out.append((frontier,(closed|prev)&~x,f,r-dr,s-ds,n,m))
        return out
    @cache
    def count(old,closed,forbid,r,s,k,a,b):
        if k==0:
            return int(a==b==s==r==0 and len(old)==1 and (closed|sum(old))==full)
        if min(a,b)<0 or max(a,b)>k*(w//2):
            return 0
        if a+b>k*(w-max(0,closed.bit_count()-s)) or a+b<k+r:
            return 0
        return sum(count(old2,closed2,f,rr,ss,k-1,b-n+m,a-m)
                   for old2,closed2,f,rr,ss,n,m in steps(old,closed,forbid,r,s))
    ans=[]
    for r in range(3):
        ans.append(count((),0,0,r,2-r,h,32,32))
        print("Independent transfer",w,h,r,ans[-1],flush=True)
    count.cache_clear()
    steps.cache_clear()
    return tuple(ans)

def good(a,b):
    # count each filled square once by its minimum raw bit index.
    return np.bitwise_count(a & b & (b>>5) & (a>>6))+np.bitwise_count(b & (a>>1) & (a>>6) & (b>>6)) == 44
def has_hole(a,b):
    return ((b & (b<<1) & (b<<6) & (b>>5) & ~a)
          | (a & (a>>1) & (a<<5) & (a>>6) & ~b)) != 0

def census(v):
    pc=np.bitwise_count
    spread=np.array([sum(((x>>i)&1) << (2*i) for i in range(4)) for x in range(16)],np.uint8)
    rev=np.array([int(f"{x:08b}"[::-1],2) for x in range(256)],np.uint8)
    def row(a,b,y):
        i=11*y
        z=(a,b)
        return spread[(z[y%2]>>(i//2)) & 15] | (spread[(z[1-y%2]>>((i+1)//2)) & 15]<<1)
    def scores(a,b,ys):
        f,g,h=(row(a,b,y) for y in ys)
        def score(x,y,z):
            return (x.astype(np.uint32)<<16) | (y.astype(np.uint32)<<8) | z
        return score(f,g,h),score(rev[f],rev[g],rev[h])
    total=np.zeros((3,5),np.int64)
    v.init(8,11)
    g,n = v.dense_graph(8,11,0,21)
    assert v.S==11 and int(n[0])==801857567
    cols=[tuple(np.uint64(sum(1<<((x+11*y)//2)
                    for y in range(11) if (x+y)%2==c)) for c in (0,1))
          for x in (0,7)]
    hist=np.zeros(4,np.int64)
    for a,b in v.layouts(8,g,0,True):
        flags = [((a&m)|(b&n))!=0 for m,n in cols]
        tight = flags[0]&flags[1]
        a,b=a[tight],b[tight]
        check=good(a,b)
        vacancy=has_hole(a,b)
        hist+=np.bincount(check.astype(np.uint8)*2+vacancy,minlength=4)
        f=check & ~vacancy
        assert np.array_equal(f,v.hole_free(a,b))
        a,b=a[f],b[f]
        r=53-pc(a&b)-pc(b&(a>>1))
        s=56-pc(a&(b>>5))-pc(b&(a>>6))
        assert ((r<3) & (r+s==2) & (pc(a)==32) & (pc(b)==32)).all()
        t,u=scores(a,b,(0,1,2))
        x,y=scores(a,b,(10,9,8))
        assert ((t<=u)&(t<=x)&(t<=y)).all()
        ties=1+(t==u)+(t==x)+(t==y)
        total+=np.bincount(r*5+ties,minlength=15).reshape(3,5)
    assert list(hist)==[16241762,16920162,150634605,2311743]
    print("Tight boards by square count and singleton holes",hist,hist.sum())
    assert not total[:,0].any() and total.sum()==hist[2]
    sums=total[:,1:] @ np.array([48,24,16,12])
    assert not (sums%12).any()
    print("retained",total.sum(axis=1),total.sum(),flush=True)
    print("symmetry break ties",total,flush=True)
    print("full",sums//12,(sums//12).sum(),flush=True)

    return tuple(sums//12)

def audit(v):
    expected=row_counts(8,11)
    assert expected==(286925104,255688112,56535212)
    assert census(v)==expected
    print("PASS p21 connected hole-free geometry")

if __name__=="__main__":
    import proof
    audit(proof)
