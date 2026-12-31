from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'outputs'))
from independent import sew,certified_smith

def voltage(word,q,coordinates=()):
    fcs,cycles=sew(word)
    # Bipartite integral flow between the f- and g-orbits.
    h=len(fcs)
    weights={}
    need=[1]*(h+len(cycles))
    links={}
    for j,cyc in enumerate(cycles):
        for i,b in cyc:
            e=i,b
            links[e]=i,h+j
            if len(fcs[i])==1:
                weights[e]=pow(3,-1,q)
                need[i]=0
                need[h+j]-=weights[e]
    parent=list(range(len(need)))
    def reprt(a):
        while parent[a]!=a:
            a=parent[a]
        return a
    spare=[]
    edges={}
    for e,(i,j) in links.items():
        if e in weights:continue
        x,y=reprt(i),reprt(j)
        if x!=y:
            parent[x]=y
            edges[e]=i,j
        else:
            w=coordinates[len(spare)] if coordinates else 0
            weights[e]=w
            spare.append(e)
            need[i]-=w
            need[j]-=w
    while edges:
        deg=Counter(x for edge in edges.values() for x in edge)
        e=next(e for e,(u,v) in edges.items() if min(deg[u],deg[v])==1)
        i,j=edges.pop(e)
        if deg[j]==1:i,j=j,i
        weights[e]=w=need[i]%q
        need[i]-=w
        need[j]-=w
    assert all(x%q==0 for x in need)
    assert all((sum(weights[i,b] for b in range(len(fc)))*(3//len(fc))-1)%q==0 for i,fc in enumerate(fcs))
    assert all((sum(weights[e] for e in cyc)-1)%q==0 for cyc in cycles)
    return fcs,cycles,weights,len(spare)

def numbers(word,q,coordinates=()):
    fcs,cycles,w,k=voltage(word,q,coordinates)
    verts=list(dict.fromkeys(i for f in fcs for i in f))
    n=len(verts)
    C=[[0]*(q*n) for _ in range(q*n)]
    Q=[[0]*(q*n) for _ in range(q*n)]
    for cyc in cycles:
        for j,(u,b) in enumerate(cyc):
            i=verts.index(fcs[u][b])
            g=0
            for l,(a,x) in enumerate(cyc[j:]+cyc[:j]):
                g=(g+w[a,x])%q
                t=verts.index(fcs[a][(x+1)%len(fcs[a])])
                for z in range(q):
                    row=t+n*((g+z)%q)
                    col=i+n*z
                    C[row][col]+=1
                    if l==0:Q[col][row]+=1
            assert t==i and g==1
            # Socle and idempotent replace two paths at degree one.
    for i in range(n*q):
        C[i][i]+=1
        C[(i+n)%(n*q)][i]-=1
    assert all(C[i][j]==C[j][(i-n)%(n*q)] for i in range(n*q) for j in range(n*q))
    G=[[sum(C[k][j] for k in range(i,n*q,n)) for j in range(n)] for i in range(n)]
    smith=Counter(certified_smith(C))
    smithG=Counter(certified_smith(G))
    if q==2:
        Z=[[C[i][j]-C[i+n][j] for j in range(n)] for i in range(n)]
        assert all(Z[i][j]==-Z[j][i] for i in range(n) for j in range(n))
        minus=Counter(certified_smith(Z))
    else:minus=None
    return smith,smithG,minus,k,w,C,Q

if __name__=='__main__':
    for word in ['AA','BB','AAAA','BBBB','A','AB','AAAAAA','HH']:
        for q in (2,3,4,5,6):
            try: sm,smG,smminus,k,w,C,Q=numbers(word,q)
            except (AssertionError,ValueError):continue
            print(word,q,k,sm,smG,smminus)

