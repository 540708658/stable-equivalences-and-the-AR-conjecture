"""Test WSA radical modules. Read previously enumerated candidate strings in the tame project.
Use python -B. Computations are over integers, the tests on top are independent of characteristic.
"""
import sys
from pathlib import Path
from collections import defaultdict,Counter
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'2026-12-27/tame-stable-ar-euler/outputs'))
from check_radicals import Surface, canonical, inverse

def stable(A,w,extra=False):
    if isinstance(w,int):vs,act,peaks,valleys=[w],{},[0],[0]
    else:vs,act,peaks,valleys=A.data(w)
    pos=defaultdict(list)
    for i,v in enumerate(vs):pos[v].append(i)
    rows=[]
    for v in set(A.s[a] for u in pos for a in A.inc[u]):
        alpha,beta=A.out[v]
        var=[(a,i) for a in (alpha,beta) for i in pos[A.t[a]]]
        graph=defaultdict(list)
        eqs=defaultdict(list)
        for a,i in var:
            for b,path in [(a,(A.f[a],)),(A.bar[a],A.U[a])]:
                j=i
                for c in path:
                    j=act.get((j,c))
                    if j is None:break
                if j is not None:eqs[b,j].append((a,i))
        for eq in eqs.values():
            assert 1<=len(eq)<=2
            x=eq[0]
            y=eq[1] if len(eq)==2 else None
            graph[x].append(y)
            if y is not None:graph[y].append(x)
        unvisited=set(var)
        groups=[]
        while unvisited:
            item=unvisited.pop()
            part={item}
            stack=[item]
            while stack:
                x=stack.pop()
                for y in graph.get(x,[]):
                    if y not in part:
                        part.add(y);unvisited.discard(y);stack.append(y)
            if None not in part:groups.append(part)
        # Restrictions of P_v to W_v, computed as unit incidence vectors.
        res=[]
        for j in pos[v]:
            z={(a,act[j,a]) for a in A.out[v] if (j,a) in act}
            if not z:continue
            assert set().union(*(part for part in groups if part<=z))==z
            res.append(z)
        assert len(res)==len(set(pos[v]).difference(valleys))
        ext=len(groups)-len(res)
        hits=[part for part in groups if any(i in peaks for a,i in part)]
        # One can choose representatives by removing one part from each disjoint restriction.
        for z in res:
            part=next(part for part in groups if part<=z)
            groups.remove(part)
        assert len(groups)==ext
        for part in groups:
            row=(v,tuple(sorted((a,i) for a,i in part if i in peaks)))
            rows.append(row+(tuple(sorted(part)),) if extra else row)
    return sorted(rows)

def test(A):
    V=[w for w in A.candidates() if A.generated(w)]+list(A.q0)
    profiles=Counter()
    eg={}
    for w in V:
        rows=stable(A,w)
        p=1 if isinstance(w,int) else len(A.data(w)[2])
        profile=(p,sum(bool(r) for a,r in rows),len(rows))
        profiles[profile]+=1
        eg[profile]=w
    print('total including simples, excluding bands and W:',len(V))
    print('peaks, top directions, stable maps',sorted(profiles.items()))
    return V

if __name__=='__main__':
    for word,q in [('AA',1),('AA',2),('BB',2),('AA',4)]:
        A=Surface(word,q)
        print(word,q,flush=True)
        test(A)
