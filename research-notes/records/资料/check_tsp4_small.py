"""Higher-rank small quivers for the tame period-four symmetric case.

Run python check_tsp4_small.py --n 7.  Requires check_tsp4_rank4.py.
This extends the search by the size of the active part, with no restriction
to a prescribed model of the symplectic space.  Python 3.10+, stdlib.
"""
import argparse
import sys
from collections import Counter,defaultdict
from itertools import combinations
from math import gcd
from functools import cache
import check_tsp4_rank4 as prev


def graphs(n,rank):
    pool=[((0,),)]
    for k in range(2,n+1):
        new={}
        for u in pool:
            degrees=[sum(r) for r in u]
            # Add a vertex of least degree. All old neighbours of lower
            # degree must receive an edge. Ranks can increase by at most two.
            min_d=int(k==n)
            max_d=min(k-1,1+min(degrees),4)
            for d in range(min_d,max_d+1):
                low=[i for i,a in enumerate(degrees) if a<d]
                if len(low)>d or any(a<d-1 for a in degrees):continue
                if sum(degrees)+2*d>4*k:continue
                for extra in combinations([i for i,a in enumerate(degrees) if d<=a<8],d-len(low)):
                    neigh=set(low)|set(extra)
                    row=tuple(int(i in neigh) for i in range(k-1))
                    v=tuple(r+(a,) for r,a in zip(u,row))+(row+(0,),)
                    if k==n and any(sum(r)==1 and v.count(r)%2 for r in v):continue
                    h=prev.rank_two(v)
                    if h>rank or h+2*(n-k)<rank:continue
                    # 4I - U positive semidefinite on every induced subgraph
                    if not prev.exact_psd([[4*(i==j)-x for j,x in enumerate(r)] for i,r in enumerate(v)]):continue
                    new.setdefault(prev.canonical_oriented(v),v)
        pool=list(new.values())
    for v in pool:
        nodes=sorted(set(v),key=lambda r:(-sum(r),r))
        representatives=[v.index(x) for x in nodes]
        u=tuple(tuple(x[i] for i in representatives) for x in nodes)
        m=tuple(v.count(x) for x in nodes)
        yield u,m


def get_active(n,rank):
    out={}
    for k in range(rank+1,n+1):
        counts=Counter()
        for u,m in graphs(k,rank):
            counts['graphs']+=1
            for t,blocks in prev.paired_graphs(u,m):
                counts['pairs']+=1
                for w in prev.orient(t,blocks,u):
                    counts['oriented']+=1
                    if not prev.weak_kernel(w):continue
                    counts['weak kernel']+=1
                    out.setdefault(prev.active_key(w),w)
        print('k',k,counts,'total active',len(out),flush=True)
    return out


def candidates(active,n):
    opts=prev.trim_local(active)
    out=defaultdict(list)
    for idx,x in opts.items():
        for q,d in prev.completions(active[idx],x,opts):
            if len(q)<=n:
                out[idx,len(q)].append((q,d))
    print('Candidates',sum(map(len,out.values())),len(out),flush=True)
    out=prev.prune(out)
    prev.verify_candidates(active,out)
    return out


def regular_neighbours(q):
    # Jaworska-Pastuszak--Skowyrski, Proposition 2 (journal version).
    a=list(map(sum,zip(*q)))
    b=list(map(sum,q))
    if max(a+b)>2:
        return True
    reg={i for i in range(len(q)) if a[i]==b[i]==1}
    for i in range(len(q)):
        if a[i]==1 and b[i]==2 and not any(q[i][j] for j in reg):
            return False
        if b[i]==1 and a[i]==2 and not any(q[j][i] for j in reg):
            return False
    return True


def final_test(out,witnesses=False):
    keep={}
    lost=Counter()
    for key,rows in out.items():
        vals=[]
        for q,d in rows:
            if regular_neighbours(q):
                vals.append((q,d))
            else:
                if witnesses:print('Proposition 2',key,prev.display(q))
                lost[len(q)]+=1
        if vals:
            keep[key]=vals
    print('Failed Proposition 2',dict(lost),flush=True)
    return prev.prune(keep)


def run(n,rank,witnesses=False):
    active=list(get_active(n,rank).values())
    out=candidates(active,n)
    print('Before three layers',sorted(Counter(n for (_,n),v in out.items() for _ in v).items()),flush=True)
    out=prev.triple_filter(out,witnesses)
    out=final_test(out,witnesses)
    print('Unresolved:',sorted(out))
    for k,v in out.items():
        for q,d in v:print(k,prev.display(q),d)
    if out:raise SystemExit('Some candidates remain.')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--n',type=int,default=7)
    p.add_argument('--rank',type=int,default=6)
    p.add_argument('--witnesses',action='store_true')
    a=p.parse_args()
    run(a.n,a.rank,a.witnesses)
