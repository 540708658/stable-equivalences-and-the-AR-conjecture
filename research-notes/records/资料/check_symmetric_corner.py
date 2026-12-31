"""Check the three-vertex example in section 9 of the symmetric corner notes.

Run with Python 3. No external packages are needed.
The symbols A, D, U, H and L refer to the old matrix block, the corner
fRf, the two off-diagonal blocks U and its B-dual, and the tensor space.
D(i,l) is a path of length l beginning at i. The last coordinate of every
other basis label is a power of x relative to the indicated generator.
We represent vectors by sparse dictionaries. Rank after quotienting by
the trace radical is computed by pairing with every basis vector.
"""

# Direct calculation in the path basis. Vertex 0 of the old algebra is e.
# idx 0,1 are the two free summands, 2,3 the two simple summands.
def dim(i):return 3 if i<2 else 1
def unit(x):return {x:1}
def vec(*terms):
    ret={}
    for v,c in terms:
        if c: ret[v]=ret.get(v,0)+c
    return {v:c for v,c in ret.items() if c}
def mul(v,z):
    res={}
    for x,a in v.items():
        for y,b in z.items():
            for h,c in prod(x,y).items():res[h]=res.get(h,0)+a*b*c
    return {h:c for h,c in res.items() if c}
def D(i,l):return ('D',i,l)
def A(i,j,q=0):return ('A',i,j,q)
def U(i,j=0,q=0):return ('U',i,j,q)
def H(i,j=0,q=0):return ('H',i,j,q)
def L(i,j,q=0):return ('L',i,j,q)
from functools import lru_cache
@lru_cache(None)
def prod(x,y):
    if x[0]=='L':
        _,i,j,q=x
        if y[0] in ("U", "L", "D"):
            return mul(unit(U(i,0,q)),mul(unit(H(0,j)),unit(y)))
        return {}
    if y[0]=='L':
        _,k,l,r=y
        if x[0] in ('D','H'):
            return mul(mul(unit(x),unit(U(k,0,r))),unit(H(0,l)))
        return {}
    if x[0]=='D':
        _,i,a=x
        j=(i+a)%3
        if y[0]=='D' and y[1]==j and a+y[2]<=6:
            return unit(D(i,a+y[2]))
        if y[0]=='U' and y[1]%2==j-1:
            _,k,l,r=y
            z=(i+a-j)//3
            if z==0: return unit(U(i-1+k//2*2,l,r))
            if z>=2:return {}
            if k>=2: return {U(i-1,l,2):-1}
            return vec((U(i-1+2,l,0),int(r==0)),(U(i-1,l,r+1),-int(r<2)))
        return {}
    if y[0]=='D':
        if x[0]!='H':return {}
        _,i,j,q=x
        _,k,a=y
        if j%2!=k-1:return {}
        l=(k+a)%3
        result={}
        for t in [l-1,l+1]:
            ev=mul(unit(x),mul(unit(y),unit(U(t))))
            for term,c in ev.items():
                deg=term[-1]-(3-dim(t))
                assert 0<=deg<dim(t)
                result[H(i,t,deg)]=c
        return result
    a,i,j,q=x; b,k,l,r=y
    if j!=k:return {}
    if a+b=='AA' and q+r<3:return unit(A(i,l,q+r))
    if a+b=='UA' and q+r<dim(i):return unit(U(i,l,q+r))
    if a+b=='AH' and q+r<dim(l):return unit(H(i,l,q+r))
    if a+b=='HU' and q+r<dim(j):return unit(A(i,l,3-dim(j)+q+r))
    if a+b=='UH' and q+r<min(dim(i),dim(l)):return unit(L(i,l,q+r))
    return {}
D0=[D(i,l) for i in (1,2) for l in range(7) if (i+l)%3]
L0=[L(i,j,q) for i in range(4) for j in range(4) for q in range(min(dim(i),dim(j)))]
def basis(m):
    return D0+L0+[A(i,j,q) for i in range(m) for j in range(m) for q in range(3)]+[t for i in range(4) for j in range(m) for q in range(dim(i)) for t in (U(i,j,q),H(j,i,q))]
def trace(z):
    return sum(c*(1 if t[0]=='D' and t[2]==6 else -1 if t[0]=='L' and t[1]==t[2] and t[-1]==dim(t[1])-1 or t[0]=='A' and t[1]==t[2] and t[-1]==2 else 0) for t,c in z.items())
def pairing(x,y):return trace(prod(x,y))
def rank(mat,p):
    M=[[v%p for v in row] for row in mat];r=0
    for j in range(len(M[0])):
        z=next((i for i in range(r,len(M)) if M[i][j]),None)
        if z is None:continue
        M[r],M[z]=M[z],M[r];inv=pow(M[r][j],-1,p)
        for i in range(r+1,len(M)):
            if M[i][j]:
                c=inv*M[i][j]
                M[i]=[(a-c*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
def dimquot(cols,p,B):
    return rank([[trace(mul(c,unit(y))) for y in B] for c in cols],p)
def assoc(B):
    for x in B:
        for y in B:
            assert pairing(x,y)==pairing(y,x)
            for z in B:
                if not prod(x,y) and not prod(y,z):continue
                lhs=mul(prod(x,y),unit(z));rhs=mul(unit(x),prod(y,z))
                assert lhs==rhs,(x,y,z,lhs,rhs)
    print("associativity on",len(B)**3,"basis triples checked before quotient")

# Doubling the vertex for B in the block algebra gives End(V).
B=basis(2)
B1=basis(1)
assoc(B)
edges=[vec((H(0,0,1),-1),(H(0,2),-1),(H(1,0),1)),unit(D(1,1)),vec((U(1,0),1),(U(3,1),1))]
idem=[vec((A(0,0),1),(A(1,1),1)),unit(D(1,0)),unit(D(2,0))]
path={}
for i in range(3):
    path[i,0]=idem[i]
    for j in range(7):path[i,j+1]=mul(path[i,j],edges[(i+j)%3])
vbas=[unit(t) for t in B if t[0] in ('D','L','H') or t[0] in ('A','U') and t[2]==0]
images=[path[i,j] for i in range(3) for j in range(7)]
def sub(x,y):return vec(*list(x.items()),*((k,-v) for k,v in y.items()))
for p in (2,3,5):
    assert dimquot(list(map(unit,B1)),p,B1)==45
    assert dimquot(list(map(unit,D0+L0)),p,B)==26
    assert dimquot(list(map(unit,L0)),p,B)==23
    assert dimquot(list(map(unit,D0)),p,B)==10
    assert dimquot(vbas,p,B)==56
    assert dimquot(images,p,B)==21
    assert dimquot([path[i,7] for i in range(3)],p,B)==0
    assert dimquot([sub(path[t[1],t[2]],unit(t)) for t in D0],p,B)==0
    # quotient has two nonzero idempotents and connecting arrow
    assert dimquot(list(map(unit,L0+[D(1,0),D(2,0),D(1,1)])),p,B)==26
    ranks=[dimquot([mul(path[i,6],v) for v in vbas],p,B) for i in range(3)]
    assert ranks==[6,1,1]
    assert all((trace(path[i,j])-int(j==6))%p==0 for i in range(3) for j in range(7))
    # the complement Re tensor eR
    fg=[unit(t) for t in B if t[0]=="A"]
    blocks=[]
    for t in fg:
        if not t: continue
        cand=[mul(mul(path[(-a)%3,a],t),path[0,b]) for a in range(7) for b in range(7)]
        if dimquot(images+cand,p,B)==70:
            blocks=cand
            break
    assert len(blocks)==49
    print('F',p,'Rprime 45, Dprime 26, quotient arrow survives, V 56, socle ranks',ranks,'complement Re tensor eR 49')

def insert_basis(table, row, prime, coords=None):
    """Insert a row modulo prime. Return its new pivot or None."""
    for i in sorted(table):
        if not row[i]:
            continue
        scale = row[i]
        base, base_c = table[i]
        row[:] = [(a-scale*b)%prime for a,b in zip(row,base)]
        if coords is not None:
            coords[:] = [(a-scale*b)%prime for a,b in zip(coords,base_c)]
    pivot = next((i for i,t in enumerate(row) if t), None)
    if pivot is None:
        return None
    inv = pow(row[pivot], -1, prime)
    base = [inv*a%prime for a in row]
    base_c = None if coords is None else [inv*a%prime for a in coords]
    table[pivot] = base, base_c
    return pivot

def verify_reverse(prime):
    """Check End_R(V) by evaluation on a minimal set of generators of V."""
    @lru_cache(None)
    def pair_row(t):
        return tuple(pairing(t,b)%prime for b in B)
    def row(v):
        result=[0]*len(B)
        for t,c in v.items():
            result=[(x+c*y)%prime for x,y in zip(result,pair_row(t))]
        return result
    # Left R-generators are selected by their images under socle paths.
    gens=[]
    for i in range(3):
        tab={}
        for v in vbas:
            z=mul(idem[i],v)
            if insert_basis(tab,row(mul(path[i,6],z)),prime) is not None:
                gens.append(z)
    assert len(gens)==8
    # The 14 columns of V e' are two copies of R e.
    col=[mul(path[(-a)%3,a],unit(A(t,0))) for t in range(2) for a in range(7)]
    coord={}
    for i,v in enumerate(col):
        assert insert_basis(coord,row(v),prime,[int(i==j) for j in range(14)]) is not None
    def expand(v):
        r=row(v)
        c=[0]*14
        assert insert_basis(coord,r,prime,c) is None
        return [(-val)%prime for val in c]
    tab={}
    for t in B1:
        insert_basis(tab,[a for v in gens for a in row(mul(v,unit(t)))],prime)
    assert len(tab)==45
    # Candidate generators of R' e' tensor e' R' are supported on V e'.
    left=[unit(t) for t in B1 if t[0] in ("U","A")]
    right=[unit(t) for t in B1 if t[0] in ("H","A")]
    assert len(left)==len(right)==11
    inp=[[expand(mul(v,r)) for v in gens] for r in left]
    for source in range(2):
        for target in range(2):
            temp=dict(tab)
            for block in inp:
                imgs=[]
                for c in block:
                    image=vec(*((t,c[7*source+i]*co) for i in range(7) for t,co in col[7*target+i].items()))
                    imgs.append(image)
                for s in right:
                    insert_basis(temp,[a for v in imgs for a in row(mul(v,s))],prime)
            if len(temp)==166:
                print("Reverse composition: 45 + 121 = 166, generator",source,target)
                return
    raise AssertionError('No complementary generator found')

for prime in (2,3,5):
    verify_reverse(prime)
