import itertools as it
pairs={c:(int(i)-1,int(j)-1) for c,i,j in ('a12','b23','c24','d31','e41','A21','B32','C42','D13','E14')}
# upper-case letter dual
def makestr(label,vs,arrows):
    dims=[vs.count(str(i+1)) for i in range(4)]
    act={}
    for char,edge in arrows.items():
        s,t=pairs[char]
        assert dims[s] and dims[t], (vs,char)
        act[char]=[list(edge[r*dims[s]:(r+1)*dims[s]]) for r in range(dims[t])]
        assert len(edge)==dims[s]*dims[t]
    return label,dims,act
def easy(vs,arrows):
    return makestr(vs+'/'+arrows,vs,{a:[1] for a in arrows})
def allold():
    for v in range(1,5):
        yield easy(str(v),'')
    for a,(i,j) in pairs.items():
        if a.islower():
            yield easy(str(i+1)+str(j+1),a)
    for vs,ar in [('123','abD'),('124','acE'),('312','daB'),('412','eaC'),('234','bc'),('341','de'),('1234','abcDE'),('1234','deaBC'),('1234','bcdeA')]:
        yield easy(vs,ar)
    yield makestr('U','12234',dict(a=[1,1],b=[1,0],c=[0,1],D=[1],E=[1]))
    yield makestr('V','11234',dict(d=[1,0],e=[0,1],a=[1,1],B=[1],C=[1]))
old=list(allold())
def grades(mod):
    name,ds,ar=mod
    if name=='U':
        # a into ker b, x survives, c on im a
        yield makestr('U0','12234',dict(a=[1,0],b=[0,1],c=[1,0],D=[1],E=[1]))
        return
    if name=='V':
        yield makestr('V0','11234',dict(d=[0,1],e=[1,0],a=[1,0],B=[1],C=[1]))
        return
    # Tight connected subgraph, all other edges strictly less than assigned weights
    w={'a':1,'b':1,'c':1,'d':1,'e':2,'A':3,'B':3,'C':3,'D':3,'E':2}
    for sub in it.combinations(ar.keys(),sum(ds)-1):
        z=[None]*4
        z[ds.index(1)]=0
        for _ in range(4):
            for a in sub:
                s,t=pairs[a]
                if z[s]!=None:z[t]=z[s]+w[a]
                if z[t]!=None:z[s]=z[t]-w[a]
        if any(d and a==None for d,a in zip(ds,z)):continue
        def gap(a):
            s,t=pairs[a];return z[t]-z[s]-w[a]
        if any(gap(a)<0 for a in ar):continue
        tight=''.join(a for a in ar if gap(a)==0)
        yield makestr(name+'|'+tight,''.join(str(i+1)*d for i,d in enumerate(ds)),{a:[1] for a in tight})
def unique(m):
    return list({x[0]:x for x in grades(m)}.values())
def ends(m):
    n,ds,ar=m
    z=[2*d for d in ds]
    assert all(len(a)==1 or len(a[0])==1 for a in ar.values())
    for a in 'abcdeDB':
        if a in ar:
            i,j=pairs[a];z[i]-=1;z[j]-=1
    return tuple(z)
def rank(M,n):
    M=[list(r) for r in M]
    rk=0
    for c in range(n):
        pivot=next((r for r in range(rk,len(M)) if M[r][c]),None)
        if pivot==None:continue
        M[rk],M[pivot]=M[pivot],M[rk]
        d=M[rk][c]
        for r in range(rk+1,len(M)):
            if M[r][c]:
                M[r]=[d*a-M[r][c]*b for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
def hh(x,y,tt=False):
    nx,dx,ax=x;ny,dy,ay=y
    entries=[(i,a,b) for i in range(4) for a in range(dy[i]) for b in range(dx[i])]
    q=len(entries)
    hh=[]
    for z,(i,j) in pairs.items():
        if z.isupper() and not(tt and z in 'DB'):continue
        for b in range(dx[i]):
            for a in range(dy[j]):
                c=[0]*q
                if z in ax:
                    for v in range(dx[j]):c[entries.index((j,a,v))]+=ax[z][v][b]
                if z in ay:
                    for v in range(dy[i]):c[entries.index((i,v,b))]-=ay[z][a][v]
                hh.append(c)
    pp=[]
    for i in range(4):
        for u in range(dy[i]):
            for v in range(dx[i]):
                c=[0]*q
                for z,(s,t) in pairs.items():
                    w=z.swapcase()
                    if s==i and w in ax and z in ay:
                        for a in range(dy[t]):
                            for b in range(dx[t]):
                                c[entries.index((t,a,b))]+=ay[z][a][u]*ax[w][v][b]
                pp.append(c)
    k=q-rank(hh,q)
    return k-rank(pp,q)
def cliques(X,tt=False):
    h=[[hh(x,y,tt) for y in X] for x in X]
    for ids in it.combinations(range(len(X)),4):
        if any(h[i][j]!=(i==j) for i in ids for j in ids):continue
        if any(not any(h[i][j] for i in ids) for j in range(len(X))):continue
        yield ids
if __name__=='__main__':
    for i,x in enumerate(old):print(i,x[0],hh(x,x),[(g[0],ends(g)) for g in unique(x)])
    C=list(cliques(old))
    print('n',len(C))
    for ids in C:
        oo=[old[i] for i in ids]
        ok=False
        for p in it.product(*map(unique,oo)):
            if tuple(map(sum,zip(*map(ends,p))))!=(2,2,2,2):continue
            if not any(hh(x,y,True)!=(i==j) for i,x in enumerate(p) for j,y in enumerate(p)):
                ok=True;break
        if not ok:
            print('bad',ids,[x[0] for x in oo])

