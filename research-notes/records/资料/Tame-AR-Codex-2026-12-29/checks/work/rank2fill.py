from rank2cores import *
def null(M):
    from fractions import Fraction
    a=[list(map(Fraction,row)) for row in M]
    n=len(a); k=0; pivs=[]
    for j in range(n):
        i=next((ii for ii in range(k,n) if a[ii][j]),-1)
        if i<0:continue
        a[k],a[i]=a[i],a[k]; z=a[k][j]; a[k]=[v/z for v in a[k]]
        for t in range(n):
            if t!=k and a[t][j]:
                z=a[t][j]
                a[t]=[v-z*w for v,w in zip(a[t],a[k])]
        pivs.append(j);k+=1
    for j in range(n):
        if j not in pivs:
            v=[0]*n
            v[j]=1
            for i,p in enumerate(pivs): v[p]=-a[i][j]
            yield v
def mv(M,x):return [sum(a*b for a,b in zip(r,x)) for r in M]
def saturated(d,Q):
    n=len(d)
    O=opp(d,Q);Q2=mul(Q,Q)
    M=[[d[i]*4*(i==j)-sum(d[k]*Q[k][i]*Q[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    for y in null(M):
        x=mv(Q,y)
        assert min(y)>=0 and min(x)>=0
        if mv(Q,x)!=[2*i for i in mv(O,y)]:return False
        for i in range(n):
            for j in range(n):
                if (x[i] or y[j]) and Q2[i][j]<O[i][j]:return False
    return True
def degtest(d,Q):
    O=opp(d,Q);n=len(d)
    for T,R in ((Q,O),(O,Q)):
        for i,row in enumerate(T):
            if sum(row)>=3:
                if sum(R[i])==1:return False
                if not any(row[j] and sum(R[j])==1 for j in range(n)):return False
            if sum(row)==1 and sum(R[row.index(1)])==1:return False
    return True
def eligible(c,d,Q):
    if d.count(2)%2!=c%2 or d.count(1)<(3-c):return False
    if not isok(d,Q) or not degtest(d,Q):return False
    if not isok(d,offset(d,Q)):return False
    if not saturated(d,Q):return False
    return True

def fill(c,core):
    d,Q=build(c,core)
    if 2 not in d:return
    n=len(d)
    ed=list(combinations(range(n),2))
    def branch(S,P):
        if not eligible(c,S,P):return
        yield tuple(S),tuple(''.join(map(str,row)) for row in P)
    def leaves(S,P,i=0):
        yield from branch(S,P)
        for j in range(i,n):
            if sum(P[j])>=4:continue
            d2=S+[S[j]]
            q2=[r+[int(t==j)] for t,r in enumerate(P)]
            for loop in (0,1):
                Q2=q2+[[int(t==j) for t in range(len(P))]+[loop]]
                if isok(d2,Q2):yield from leaves(d2,Q2,j+1)
    def loops(i=0):
        yield from leaves(d,Q)
        for j in range(i,n):
            Q[j][j]+=1
            if isok(d,Q):yield from loops(j+1)
            Q[j][j]-=1
    def edges(k=0):
        yield from loops()
        for z in range(k,len(ed)):
            i,j=ed[z]
            a=max(d[i],d[j])//d[i]
            b=max(d[i],d[j])//d[j]
            Q[i][j]+=a;Q[j][i]+=b
            if isok(d,Q):yield from edges(z+1)
            Q[i][j]-=a;Q[j][i]-=b
    yield from edges()
def all_fill(c):
    return sorted({x for V in cores(c) for x in fill(c,V)})
if __name__=='__main__':
    for c in (1,2):
        print('case',c)
        L=all_fill(c)
        print(len(L),Counter((d.count(1),d.count(2)) for d,Q in L))
        for d,Q in L:
            if sum(d)!=6:print(''.join(map(str,d)),*Q)

