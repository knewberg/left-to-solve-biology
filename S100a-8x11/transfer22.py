"""Independent run-graph border transfer on occupied rows for S100a at 8×11, p(K)=22."""
from functools import cache

def row_counts(w,h):
    full=(1<<w)-1
    masks=[[] for _ in range(4)]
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
        if len(out)>4:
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
                if (x & (forbid | (forbid>>8))) or (x & (x>>1) & (forbid>>16)):
                    continue # creates a four-sided missing cell
                ds=(x&closed).bit_count()
                if ds>s:
                    continue
                frontier=join(old,x)
                if not frontier:
                    continue
                gap1=(x<<1)&(x>>1)&~x
                start1=gap1&prev
                start2=(x<<1)&(x>>2)&~(x|(x>>1))&prev&(prev>>1)
                extend=gap1&(forbid&255)
                f=start1|(extend<<8)|(start2<<16)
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
    for r in range(4):
        ans.append(count((),0,0,r,3-r,h,32,32))
        print(w,h,r,ans[-1],count.cache_info(),steps.cache_info(),flush=True)
        count.cache_clear()
        steps.cache_clear()
    return tuple(ans)

if __name__=="__main__":
    print(row_counts(8,11))
