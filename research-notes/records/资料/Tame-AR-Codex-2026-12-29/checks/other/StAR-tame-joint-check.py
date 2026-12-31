"""Exact rank checks for Omega^2 of the simple family on the two base surfaces."""
from pathlib import Path
from runpy import run_path
rank=run_path(str(Path(__file__).with_name("StAR-tame-base-check.py")))["rank"]
def tp(M):
    return list(zip(*M))
def times(M,N):
    return [[sum(a*b for a,b in zip(r,c)) for c in tp(N)] for r in M]
def sub(M,N,subtract_identity=False):
    return [[x-y-int(subtract_identity and i==j)
             for j,(x,y) in enumerate(zip(r,c))] for i,(r,c) in enumerate(zip(M,N))]
def run(faces):
    V=list(dict.fromkeys(''.join(faces)))
    arrows=[(x,y) for f in faces for x,y in zip(f,f[1:]+f[0])]
    Q=[[arrows.count((x,y)) for y in V] for x in V]
    # s(Omega^2 S_i)_v=Q[i,v], t(Omega^2 S_i)_v=Q[v,i].
    R,T=tp(Q),Q
    P,W=tp(R),tp(T)
    L=(sub(times(T,W),P,True)+sub(times(R,P),W,True)+sub(times(T,P),times(R,W)))
    n=len(V)
    print("Vertices",n)
    for p in 0,2,3,5,7,11:
        r=rank(P+W,p)
        loss=n-rank(L,p)
        print(p,rank(Q,p),r,loss)
        assert loss==0
        if p==2: assert r==n-1
if __name__=="__main__":
    run("xyz xyw pqw p01 q20 z67 186 278".split())
    run("xyz xyw pqw 0 p01 6 q67 z17".split())

