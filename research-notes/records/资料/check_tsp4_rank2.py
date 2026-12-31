"""Integer checks for the mod-2 rank two case of the period-four counting problem.

Run with Python 3.10+ and no dependencies.  An entry q[i][j] counts arrows i -> j.
The accompanying note states the mathematical tests and the precise result.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from fractions import Fraction
import argparse


def transpose(a):
    return tuple(zip(*a))


def freeze(a):
    return tuple(tuple(r) for r in a)


def degree_bound(a):
    return all(sum(x*x for x in row) <= 4 for m in (a,transpose(a)) for row in m)


def stable_matrix(q):
    return freeze([[a-b for a,b in zip(r,c)] for r,c in zip(q,transpose(q))])


def positive_part(m):
    return freeze([[max(0,x) for x in row] for row in m])


def psd(a):
    # Exact unpivoted Schur complements, including the singular case.
    a=[list(r) for r in a]
    for i in range(len(a)):
        if a[i][i]<0:
            return False
        if a[i][i]==0:
            if any(a[i][i+1:]):
                return False
            continue
        for j in range(i+1,len(a)):
            if a[j][i]:
                x=Fraction(a[j][i],a[i][i])
                for k in range(i+1,len(a)):
                    a[j][k]-=x*a[i][k]
    return True


@cache
def tame2(q):
    if not degree_bound(q):
        return False
    return psd([[4*(i==j)-sum(x*y for x,y in zip(r,s)) for j,s in enumerate(q)]
                for i,r in enumerate(q)])


def display(q):
    return ' '.join(''.join(str(x) for x in row) for row in q)


def parts(m):
    # m has no zero row, and has mod-2 rank two.
    classes=defaultdict(list)
    for i,r in enumerate(m):
        classes[tuple(x%2 for x in r)].append(i)
    assert 2<=len(classes)<=3
    return list(map(tuple,classes.values()))+[()]*(3-len(classes))


@cache
def canonical(m):
    # In the last part, retain only the unit entries. Deleted doubles pair the
    # sources and sinks of the unit quiver within each colour class.
    # For safety, encode the actual matching inside the two smaller parts.
    # The last part is sorted after dropping its internal doubles.  This
    # is harmless: every matching is equivalent by permuting equal columns.
    best=None
    for a,b,c in permutations(parts(m)):
        if len(a)>len(b) or len(b)>len(c):
            continue
        for x in permutations(a):
            for y in permutations(b):
                d=x+y
                for sign in (1,-1):
                    seq=(len(a),len(b),len(c),
                         tuple(sign*m[i][j] for i in d for j in d),
                         tuple(sorted(tuple(sign*m[i][j] for i in d) for j in c)))
                    if best is None or seq<best:
                        best=seq
    return best


def fill_doubles(u,groups):
    # Across colours entries are +/-1.  Each vertex seeing unit arrows
    # of only one sign must have a double arrow of the other sign.
    m=[list(r) for r in u]
    for group in groups:
        sinks=[i for i in group if max(m[i])==0]
        sources=[i for i in group if min(m[i])==0]
        if len(sinks)!=len(sources):
            return None
        for i,j in zip(sinks,sources):
            m[i][j]=2
            m[j][i]=-2
    return freeze(m)


def enumerate_active():
    out={}
    for k in range(3,17):
        for a,b in combinations_with_replacement(range(k+1),2):
            c=k-a-b
            if not (0<=a<=b<=c and b>=1 and a+b<=8 and a*b+(a+b)*c<=2*k):
                continue
            A,B,C=range(a),range(a,a+b),range(a+b,k)
            if any(k-len(g)>8 for g in (A,B,C) if g):
                continue
            # Permute the last class so its columns (against A and B) are sorted.
            words=[col for col in product((-1,1),repeat=a+b)
                   if max(col.count(-1),col.count(1))<=4]
            for block in product((-1,1),repeat=a*b):
                u=[[0]*k for _ in range(k)]
                for (i,j),v in zip(product(A,B),block):
                    u[i][j]=v
                    u[j][i]=-v
                for cols in combinations_with_replacement(words,c):
                    for j,col in zip(C,cols):
                        for i,v in enumerate(col):
                            u[i][j]=v
                            u[j][i]=-v
                    if any(max(r.count(1),r.count(-1))>4 for r in u):
                        continue
                    m=fill_doubles(u,(A,B,C))
                    if m is not None and tame2(positive_part(m)):
                        key=canonical(m)
                        out.setdefault(key,m)
    return out


def add_pair(q,i,j):
    m=[list(r) for r in q]
    m[i][j]+=1
    if i!=j:
        m[j][i]+=1
    return freeze(m)


def add_isolated(q,i):
    # Attach a new zero row of the signed matrix by a single two-cycle.
    extended=tuple(r+(0,) for r in q)+((0,)*(len(q)+1),)
    return add_pair(extended,i,len(q))


def attach(q,ids):
    if not ids:
        if len(q)>=6:
            yield q
        return
    i,*rest=ids
    yield from attach(q,rest)
    for j in rest:
        p=add_pair(q,i,j)
        if tame2(p):
            yield from attach(p,[x for x in rest if x!=j])
    p=add_isolated(q,i)
    if tame2(p):
        yield from attach(p,rest)


def loops(q,i=0):
    if i==len(q):
        yield q
        return
    yield from loops(q,i+1)
    p=add_pair(q,i,i)
    if tame2(p):
        yield from loops(p,i+1)


def mut(q,i):
    # New simple basis: S'_i=-S_i, S'_j=S_j+q[j][i] S_i for j != i.
    t=stable_matrix(q)
    return freeze([[-t[j][k] if j==i or k==i else
                    t[j][k]+q[j][i]*t[i][k]+t[j][i]*q[k][i]
                    for k in range(len(q))] for j in range(len(q))])


@cache
def drop_isolated(t):
    active=[i for i,r in enumerate(t) if any(r)]
    m=freeze([[t[i][j] for j in active] for i in active])
    if 2*len(m)<len(t) or not tame2(positive_part(m)):
        return None
    if any(min(r)>=0 or max(r)<=0 or (2 in r and -2 in r) for r in m):
        return None
    return canonical(m)


def biregular(q):
    return all(sum(r)==sum(c) and sum(r) in (1,2) for r,c in zip(q,transpose(q)))


def arrows_on_three_layers(q,x,y,z):
    n=len(q)
    return sum(a*a for u in (x,y,z) for a in u)-sum(
        q[i][j]*(x[i]*y[j]+y[i]*z[j]-z[i]*x[j]) for i in range(n) for j in range(n))


@cache
def bad_triple(q,bound=1):
    # Optimise over y, then clear denominators. The output is a negative
    # integral witness, not a test for copositivity in the converse direction.
    n=len(q)
    qt=transpose(q)
    def matv(mat,x):
        return tuple(sum(a*b for a,b in zip(r,x)) for r in mat)
    vec=list(product(range(bound+1),repeat=n))
    im=[matv(qt,v) for v in vec]
    ip=[matv(q,v) for v in vec]
    def norm(x):
        return sum(a*a for a in x)
    c=[4*norm(x)-norm(y) for x,y in zip(vec,ip)]
    for ix,(x,u) in enumerate(zip(vec,im)):
        b=4*norm(x)-norm(u)
        # 4*z^T*q*x - 2*x^T*q*q*z
        d=tuple(4*a-2*h for a,h in zip(ip[ix],matv(qt,u)))
        if min(d)>=0:
            continue
        for i,z in enumerate(vec):
            if b+c[i]+sum(a*y for a,y in zip(d,z))<0:
                v=(tuple(2*a for a in x),tuple(a+h for a,h in zip(u,ip[i])),
                   tuple(2*a for a in z))
                assert arrows_on_three_layers(q,*v)<0
                return v
    return None


def prune(outputs,verbose=True):
    # If some vertex has no possible target, the quiver cannot represent
    # a counterexample.  Target keys record less information than quivers.
    while True:
        old=set(k for k,cand in outputs.items() if cand)
        outputs={k:[(q,d) for q,d in cand if d<=old] for k,cand in outputs.items()}
        new={k for k,cand in outputs.items() if cand}
        if verbose:
            print('   ',sum(map(len,outputs.values())),len(new),sorted({n for _,n in new}))
        if old==new:
            break
    return {k:cand for k,cand in outputs.items() if cand}


def generate(active):
    idx={v:i+1 for i,v in enumerate(sorted(active))}
    hist=Counter()
    outputs=defaultdict(list)
    for key,m in active.items():
        for p in attach(positive_part(m),list(range(len(m)))):
            hist['two-cycles']+=1
            for q in loops(p):
                hist['loops']+=1
                if biregular(q):
                    continue
                hist['non-biregular']+=1
                targets=set()
                for i,row in enumerate(q):
                    if not row[i]:
                        target=drop_isolated(mut(q,i))
                        if target not in idx:
                            break
                        targets.add((idx[target],len(q)))
                else:
                    hist['all targets in the active list']+=1
                    outputs[idx[key],len(q)].append((q,targets))
    print(dict(hist))
    return prune(outputs)


def check(verbose=False):
    active=enumerate_active()
    print('Active matrices',len(active),sorted(Counter(map(len,active.values())).items()))
    oo=generate(active)
    print('Before three layers:',[(key,len(x)) for key,x in sorted(oo.items())])
    for key,cand in oo.items():
        for q,d in cand:
            v=bad_triple(q)
            if verbose and v:
                print('witness',key,display(q),v,arrows_on_three_layers(q,*v))
    oo={k:[(q,d) for q,d in cand if bad_triple(q) is None] for k,cand in oo.items()}
    print('Passing binary test:',sum(map(len,oo.values())))
    oo=prune(oo)
    print('Unresolved:',[(key,len(x)) for key,x in sorted(oo.items())])
    return oo


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witnesses",action="store_true",help="print integer witnesses for the last rejections")
    args=parser.parse_args()
    if check(args.witnesses):
        raise SystemExit("At least one class was not ruled out.")
