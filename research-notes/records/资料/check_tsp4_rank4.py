"""Finite quiver test in mod-2 rank four for tame period-four symmetric algebras.

Python 3.10+, standard library. From this directory run
    python check_tsp4_rank4.py --cross-check --witnesses
The optional rank-two cross-check imports the companion program.
Each exclusion uses only integer arithmetic. No sample or random choices.
"""
import argparse


from itertools import combinations, permutations, product
from collections import Counter, defaultdict
from math import gcd
from functools import cache

def exact_psd(matrix):
    a=[list(row) for row in matrix]
    # Fraction-free elimination with positive rescalings of rows.
    for i,row in enumerate(a):
        if row[i]<0: return False
        if row[i]==0:
            if any(row[i+1:]): return False
            continue
        for j in range(i+1,len(a)):
            r=a[j]
            if r[i]:
                d=gcd(row[i],r[i])
                y,x=r[i]//d,row[i]//d
                for h in range(i+1,len(a)):
                    r[h]=r[h]*x-row[h]*y
    return True

def rank_two(matrix):
    basis={}
    for row in matrix:
        v=sum((x&1)<<i for i,x in enumerate(row))
        while v:
            j=v.bit_length()
            if j not in basis:
                basis[j]=v
                break
            v^=basis[j]
    return len(basis)

def generate_graphs(size=6):
    labels=list(combinations(range(size),2))
    neighbours=[[len(set(a)&set(b))%2 for b in labels] for a in labels]
    sym=[tuple(labels.index(tuple(sorted((p[i],p[j])))) for i,j in labels) for p in permutations(range(size))]
    seen=set()
    for mask in range(1,(1<<len(labels))):
        if mask in seen: continue
        ids=tuple(i for i in range(len(labels)) if mask>>i&1)
        act=set()
        for perm in sym:
            new=tuple(perm[i] for i in ids)
            w=sum(1<<i for i in new)
            seen.add(w)
            if w==mask:act.add(tuple(ids.index(i) for i in new))
        u=[[neighbours[i][j] for j in ids] for i in ids]
        if rank_two(u)!=size-2: continue
        n=len(u)
        deg=list(map(sum,u))
        assert min(deg)>0
        if sum(deg)>4*n and min(deg)>=2:continue
        def ok(m):
            d=[sum(m[j]*a for j,a in enumerate(r)) for r in u]
            if any(x>8 or x*y>16 for x,y in zip(d,m)): return False
            return exact_psd([[4*(j==i)-x*m[j] for j,x in enumerate(r)] for i,r in enumerate(u)])
        done=set()
        def recur(m):
            m=min(tuple(m[i] for i in p) for p in act)
            if m in done:return
            done.add(m)
            if not ok(m): return
            if all(sum(m[j]*a for j,a in enumerate(r))>1 or m[i]%2==0 for i,r in enumerate(u)):
                yield tuple(labels[i] for i in ids),u,m
            for i in range(len(m)):
                yield from recur(m[:i]+(m[i]+1,)+m[i+1:])
        yield from recur((1,)*n)


def paired_graphs(u,m):
    n=sum(m)
    g=tuple(i for i,a in enumerate(m) for _ in range(a))
    groups=[tuple(j for j,b in enumerate(g) if b==a) for a in range(len(m))]
    d=[sum(a*x for a,x in zip(r,m)) for r in u]
    choices=[]
    for i,a in enumerate(m):
        if d[i]==1: choices.append([a//2] if a%2==0 else [])
        elif d[i]>4: choices.append([0])
        else: choices.append(range(a//2+1))
    cols=[[j for j in range(n) if u[i][g[j]]] for i in range(len(m))]
    for p in product(*choices):
        if any(pi and pj and u[i][j] for i,pi in enumerate(p) for j,pj in enumerate(p)):
            continue
        # Put one of each pair in the sink group and the other in the source group.
        t=[[0]*n for _ in range(n)]
        for b,h in enumerate(p):
            for i,j in zip(groups[b][:h],groups[b][h:2*h]):
                t[i][j],t[j][i]=2,-2
                for k in cols[b]:
                    t[i][k],t[k][i]=-1,1
                    t[j][k],t[k][j]=1,-1
        if any(p) and not exact_psd([[4*(i==j)-u[g[i]][g[j]]-2*(abs(t[i][j])==2) for j in range(n)] for i in range(n)]):
            continue
        yield t,tuple(v[2*h:] for v,h in zip(groups,p))

def gram_check(t):
    # Norm of the positive part. Use bitmasks for rows of unit arrows.
    support=[]
    for i,r in enumerate(t):
        if 2 in r:continue
        a=0
        for j,v in enumerate(r):
            if v==1:a|=1<<j
        if a:support.append(a)
    return exact_psd([[4*(i==j)-(a&b).bit_count() for j,b in enumerate(support)] for i,a in enumerate(support)])

def orient(t,blocks,u):
    # Remaining rows of a given label can be permuted independently.
    # Choose a lexicographically least matrix within the orbit. In each
    # block, compare the earlier columns first, then the outgoing rows.
    n=len(t)
    g={i:b for b,c in enumerate(blocks) for i in c}
    nodes=sorted(g)
    out=[r.count(1) for r in t]
    inc=[r.count(-1) for r in t]
    if any(x>4 for x in out+inc):return
    def visit(ii):
        if ii==len(nodes):
            yield tuple(tuple(r) for r in t)
            return
        i=nodes[ii]
        b=g[i]
        r=t[i]
        if ii and g[nodes[ii-1]]==b:
            prev=nodes[ii-1]
            same=all(t[prev][a]==r[a] for a in nodes[:ii-1])
        else:same=False
        # For equal column prefixes in each subsequent group, choose
        # a nondecreasing row on that interval.
        parts=[]
        for c in range(b+1,len(blocks)):
            if not u[b][c] or not blocks[c]: continue
            last=None
            for j in blocks[c]:
                col=t[j][:i]
                if col!=last:parts.append([])
                parts[-1].append(j)
                last=col
        future=sum(map(len,parts))
        lo=max(1-out[i],inc[i]+future-4)
        hi=min(4-out[i],inc[i]+future-1)
        if lo>hi:return
        for counts in product(*(range(len(B)+1) for B in parts)):
            if not lo<=sum(counts)<=hi:continue
            invalid=False
            for B,a in zip(parts,counts):
                h=len(B)-a
                for z,j in enumerate(B):
                    if z<h:
                        r[j]=-1
                        if out[j]>=4:invalid=True
                    else:
                        r[j]=1
                        if inc[j]>=4:invalid=True
            if invalid or (same and r<t[prev]):continue
            for B in parts:
                for j in B:
                    if r[j]==1:
                        t[j][i]=-1
                        inc[j]+=1
                        out[i]+=1
                    else:
                        t[j][i]=1
                        inc[i]+=1
                        out[j]+=1
            if not future or (all((r[j]>0 or out[j]!=4 or inc[i]==1) and (r[j]<0 or inc[j]!=4 or out[i]==1)
                                 for B in parts for j in B)
                              and (not ii or gram_check(t))):
                if ii+1!=len(nodes) or gram_check(t):
                    yield from visit(ii+1)
            for B in parts:
                for j in B:
                    if r[j]==1:
                        inc[j]-=1
                        out[i]-=1
                    else:
                        inc[i]-=1
                        out[j]-=1
                    t[j][i]=0
        for B in parts:
            for j in B:
                r[j]=0
    if gram_check(t):yield from visit(0)


def weak_kernel(t):
    # Integer row operations preserve the space of solutions. A nonzero,
    # entirely nonnegative or nonpositive row precludes a positive solution.
    a=[list(r) for r in t]
    k=0
    for j in range(len(a)):
        ind=next((i for i in range(k,len(a)) if a[i][j]),-1)
        if ind<0:continue
        p=a[ind]
        a[k],a[ind]=p,a[k]
        for i,r in enumerate(a):
            if i!=k and r[j]:
                d=gcd(p[j],r[j])
                x,y=p[j]//d,r[j]//d
                v=[x*z-y*w for z,w in zip(r,p)]
                if (min(v)<0)!=(max(v)>0): return False
                a[i]=v
        k+=1
    return k<len(a)

def canonical_oriented(t):
    # Refine block partition, individualizing one vertex when needed.
    def refine(cells):
        while True:
            h=[]
            for B in cells:
                if len(B)==1:h.append(B);continue
                groups=defaultdict(list)
                for i in B:
                    r=t[i]
                    groups[tuple(tuple(sorted(r[j] for j in C)) for C in cells)].append(i)
                h.extend(tuple(groups[w]) for w in sorted(groups))
            if len(h)==len(cells):return h
            cells=h
    def search(cells):
        cells=refine(cells)
        for h,B in enumerate(cells):
            if len(B)>1 and any(t[i]!=t[B[0]] for i in B):
                return min(search(cells[:h]+[(i,),tuple(j for j in B if i!=j)]+cells[h+1:]) for i in B)
        ids=[i for B in cells for i in B]
        return bytes(t[i][j]+2 for a,i in enumerate(ids) for j in ids[:a])
    return search([tuple(range(len(t)))])

def active_key(t):
    return min(canonical_oriented(t),canonical_oriented(tuple(zip(*t))))

def generate_active(size=6,verbose=True,kernel=True):
    counts=Counter()
    out={}
    gs=sorted(generate_graphs(size),key=lambda h:sum(h[2]))
    if verbose:print('Support graphs',len({l for l,_,_ in gs}),len(gs),flush=True)
    for l,u,m in gs:
        for t,blocks in paired_graphs(u,m):
            counts['pairs']+=1
            for a in orient(t,blocks,u):
                counts['oriented']+=1
                if kernel and not weak_kernel(a):continue
                counts['after kernel']+=1
                out.setdefault(active_key(a),a)
    if verbose:print('Active',counts,len(out),sorted(Counter(map(len,out.values())).items()),flush=True)
    return out


def degree_key(t):
    return tuple(sorted((r.count(1),r.count(-1),r.count(2),r.count(-2)) for r in t))

def active_degree_key(t):
    v=degree_key(t)
    return min(v,tuple(sorted((b,a,d,c) for a,b,c,d in v)))

def lower_bound(t):
    # Minimum adjacency matrix with this skew part.
    return tuple(tuple(max(0,x) for x in r) for r in t)

def norm_check(q):
    supp=[]
    for i,r in enumerate(q):
        a=0
        for j,v in enumerate(r):
            if v and (v>2 or (v==2 and (sum(r)!=2 or sum(row[j] for row in q)!=2))):
                return False
            if v==1:a|=1<<j
        if a:supp.append(a)
    return exact_psd([[4*(i==j)-(a&b).bit_count() for j,b in enumerate(supp)] for i,a in enumerate(supp)])

def with_edge(q,i,j):
    n=len(q)
    r=[list(x) for x in q]
    if j==n:
        for x in r:x.append(0)
        r.append([0]*(n+1))
    r[i][j]+=1
    if i!=j:r[j][i]+=1
    return r

def mutation(t,i,j):
    # j=-1: no pair, j=len(t): pair with one extra vertex, otherwise pair with vertex j.
    if j==len(t):
        t=tuple(r+(0,) for r in t)+((0,)*(len(t)+1),)
    a=t[i]
    b=[max(-x,0)+(k==j) for k,x in enumerate(a)]
    w=[list(r) for r in t]
    for k,r in enumerate(w):
        if k==i:
            w[k]=[-x for x in a]
        elif a[k] or b[k]:
            for h,x in enumerate(a):
                r[h]+=b[k]*x-a[k]*b[h]
                if abs(r[h])>2:return None
            r[i]=a[k]
    if any(any(r) and (min(r)>=0 or max(r)<=0 or (2 in r and -2 in r)
                       or max(r.count(1)+4*r.count(2),r.count(-1)+4*r.count(-2))>4)
           for r in w):
        return None
    ids=[i for i,r in enumerate(w) if any(r)]
    return tuple(tuple(w[i][k] for k in ids) for i in ids)

def index_active(active):
    idx=defaultdict(list)
    for no,t in enumerate(active):
        idx[active_degree_key(t)].append(no)
    sig={active_key(t):no for no,t in enumerate(active)}
    def find_key(t):
        if not t:return None
        q=idx.get(active_degree_key(t))
        if not q:return None
        return sig.get(active_key(t))
    return find_key

def local_options(t,find_key):
    k=len(t)
    q=lower_bound(t)
    # Local choices j: no restored two-cycle (-1), a leaf k, or another
    # vertex. Value (target, allow_loop). Only impose necessary tests.
    opts=[]
    for i,r in enumerate(t):
        row={}
        if 2 in r or -2 in r or max(r.count(1),r.count(-1))==4:
            poss=[-1]
        else:
            poss=[-1,k]+[j for j in range(k) if j!=i]
        for j in poss:
            if j!=-1:
                v=with_edge(q,i,j)
                if not norm_check(v):continue
            else:v=q
            target=find_key(mutation(t,i,j))
            can_loop=norm_check(with_edge(v,i,i))
            if target is not None or can_loop:
                row[j]=(target,can_loop)
        if not row:return None
        opts.append(row)
    return opts

def trim_local(active,verbose=True):
    find_key=index_active(active)
    options={}
    for no,t in enumerate(active):
        w=local_options(t,find_key)
        if w:options[no]=w
    if verbose:print('Local raw',len(options),flush=True)
    while True:
        old=set(options)
        for no,w in list(options.items()):
            for i,r in enumerate(w):
                for j,(target,loop) in list(r.items()):
                    if (target not in old and not loop) or (0<=j<len(w) and i not in w[j]):
                        del r[j]
            if any(not r for r in w):
                del options[no]
        if verbose: print('Local trim',len(options),flush=True)
        if len(options)==len(old):break
    return options


def connected(q):
    seen={0}
    todo=[0]
    while todo:
        i=todo.pop()
        for j,x in enumerate(q[i]):
            if (x or q[j][i]) and j not in seen:
                seen.add(j);todo.append(j)
    return len(seen)==len(q)

def biregular(q):
    return all(sum(row)==sum(col) and sum(row) in (1,2) for row,col in zip(q,zip(*q)))

def completions(t,opts,available):
    k=len(t)
    def add_loops(q,allowed,targets):
        if not allowed:
            if not biregular(q):
                yield tuple(tuple(r) for r in q),frozenset(targets)
            return
        i,key=allowed[0]
        if key==-1 or key in available:
            yield from add_loops(q,allowed[1:],(targets|{key}) if key!=-1 else targets)
        v=with_edge(q,i,i)
        if norm_check(v):yield from add_loops(v,allowed[1:],targets)
    def visit(q,free,allowed,targets):
        if not free:
            if len(q)>=6 and connected(q):
                yield from add_loops(q,allowed,targets)
            return
        i,*rest=free
        for j,(key,loop) in opts[i].items():
            added=allowed.copy()
            d=targets.copy()
            if loop:added.append((i,key))
            elif key in available:d.add(key)
            else:continue
            if j==-1:
                yield from visit(q,rest,added,d)
                continue
            if j==k:
                added.append((len(q),-1))
                rem=rest
                v=with_edge(q,i,len(q))
            else:
                if j not in rest or i not in opts[j]:continue
                key2,loop2=opts[j][i]
                if loop2:added.append((j,key2))
                elif key2 in available:d.add(key2)
                else:continue
                rem=[x for x in rest if x!=j]
                v=with_edge(q,i,j)
            if norm_check(v):
                yield from visit(v,rem,added,d)
    yield from visit(lower_bound(t),list(range(k)),[],set())

def prune(out,verbose=True):
    while out:
        old=set(out)
        new={}
        for (idx,n),vals in out.items():
            a=[(q,d) for q,d in vals if all((j,n) in old for j in d)]
            if a:new[idx,n]=a
        if verbose:print('Prune',sum(map(len,new.values())),len(new),sorted({n for _,n in new}),flush=True)
        if len(new)==len(out):return new
        out=new
    return out

def generate_all(active,opts,verbose=True):
    out=defaultdict(list)
    for idx,x in opts.items():
        for q,d in completions(active[idx],x,opts):
            out[idx,len(q)].append((q,d))
    if verbose:print('Candidates',sum(map(len,out.values())),len(out),flush=True)
    return prune(out,verbose)


def arrows_on_three_layers(q,x,y,z):
    n=len(q)
    return sum(a*a for u in (x,y,z) for a in u)-sum(
        q[i][j]*(x[i]*y[j]+y[i]*z[j]-z[i]*x[j]) for i in range(n) for j in range(n))


@cache
def bad_triple(q,bound=1):
    # Optimise over y, then clear denominators. The output is a negative
    # integral witness, not a test for copositivity in the converse direction.
    n=len(q)
    qt=tuple(zip(*q))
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


def triple_filter(out,verbose=False):
    new={}
    counts=Counter()
    for key,cand in out.items():
        vals=[]
        for q,d in cand:
            v=bad_triple(q)
            if not v:vals.append((q,d))
            else:
                counts[len(q)]+=1
                if verbose:
                    print('witness',key,display(q),v,arrows_on_three_layers(q,*v))
        if vals:new[key]=vals
    print('Failed three-layer test',dict(counts))
    return prune(new)

def display(q):
    return ' '.join(''.join(str(x) for x in row) for row in q)



def verify_candidates(active,out):
    for (idx,n),cand in out.items():
        for q,d in cand:
            k=len(active[idx])
            t=tuple(tuple(a-b for a,b in zip(r,c)) for r,c in zip(q,zip(*q)))
            assert tuple(r[:k] for r in t[:k])==active[idx]
            assert not any(any(r) for r in t[k:]) and norm_check(q) and connected(q)
            assert all((j,n) in out for j in d)
            # Recompute all nontrivial targets directly from the complete q.
            keys={active_key(active[j]) for j in d}
            actual=set()
            for i in range(k):
                if q[i][i]:continue
                w=tuple(tuple(-t[j][l] if j==i or l==i else
                              t[j][l]+q[j][i]*t[i][l]+t[j][i]*q[l][i]
                              for l in range(n)) for j in range(n))
                ids=[a for a,row in enumerate(w) if any(row)]
                actual.add(active_key(tuple(tuple(w[a][b] for b in ids) for a in ids)))
            assert actual==keys


def run(cross=False,witnesses=False):
    if cross:
        from check_tsp4_rank2 import enumerate_active
        original=enumerate_active()
        compare=generate_active(4,kernel=False,verbose=False)
        assert len(original)==len(compare)==57
        assert set(compare)=={active_key(t) for t in original.values()}
        print('Rank-two cross-check: all 57 active classes coincide.',flush=True)
    active=list(generate_active().values())
    opts=trim_local(active)
    out=generate_all(active,opts)
    verify_candidates(active,out)
    print('Before three layers',sorted(Counter(n for (_,n),v in out.items() for _ in v).items()))
    out=triple_filter(out,witnesses)
    print('Unresolved:',sorted(out))
    if out:raise SystemExit('Some candidates remain.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cross-check',action='store_true',help='compare two enumerations in mod-2 rank two')
    parser.add_argument('--witnesses',action='store_true',help='display the final three-layer obstructions')
    args=parser.parse_args()
    run(args.cross_check,args.witnesses)
