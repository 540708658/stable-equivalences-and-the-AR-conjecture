"""Enumerate the indecomposable quotients of sums of rad P/soc P."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'outputs'))
from check_covers import voltage
from collections import Counter,defaultdict
from itertools import combinations
from math import gcd
from functools import reduce


class Surface:
    def __init__(self,word,q):
        fcs,cycles,w,_=voltage(word,q)
        verts=list(dict.fromkeys(i for f in fcs for i in f))
        n=len(verts)
        self.n=n*q
        self.verts=verts
        self.q=q
        idx=lambda ij,r: (r%q)*2*n+1+sum(len(f) for f in fcs[:ij[0]])+ij[1]
        self.q0=range(self.n)
        self.q1=range(1,2*self.n+1)
        self.out=[[] for i in self.q0]
        self.inc=[[] for i in self.q0]
        self.s={}
        self.t={}
        self.f={}
        self.g={}
        self.L={}
        for r in range(q):
            for c in cycles:
                for k,(i,b) in enumerate(c):
                    a=idx((i,b),r)
                    j=(b+1)%len(fcs[i])
                    h=r+w[i,b]
                    self.s[a]=self.t[-a]=r*n+verts.index(fcs[i][b])
                    self.t[a]=self.s[-a]=(h%q)*n+verts.index(fcs[i][j])
                    self.f[a]=idx((i,j),h)
                    self.g[a]=idx(c[(k+1)%len(c)],h)
                    self.L[a]=len(c)-2
                    self.out[self.s[a]].append(a)
                    self.inc[self.t[a]].append(a)
        self.bar={}
        for i,(a,b) in enumerate(self.out):
            self.bar[a]=b
            self.bar[b]=a
            assert self.L[a]>1 or self.L[b]>1
        self.U={}
        for a in self.q1:
            assert self.g[a]==self.bar[self.f[a]]
            v=a; path=[]
            for _ in range(self.L[a]):
                v=self.g[v]
                path.append(v)
            self.U[a]=tuple(path)
            b=self.bar[a]
            assert self.t[v]==self.t[self.f[b]] and v!=self.f[b]
        self.finv={b:a for a,b in self.f.items()}
        self.ginv={b:a for a,b in self.g.items()}
    def halves(self):
        """Arms from a peak at the end of a string to a chosen inner position."""
        for alpha in self.q1:
            seq=()
            a=alpha
            for k in range(1,5):
                for h in range(self.L[a]+1):
                    yield k,h,seq+self.U[a][:h]
                seq+=self.U[a]+(-self.f[self.bar[a]],)
                a=self.bar[a]
    def candidates(self):
        result=set()
        arms=defaultdict(list)
        for k,h,seq in self.halves():
            if seq:
                result.add(canonical(seq))
                arms[self.t[seq[-1]],bool(h)].append((k,seq))
        for (_,valley),pieces in arms.items():
            for (k,x),(l,y) in combinations(pieces,2):
                if k+l-int(not valley)>4 or x[-1]==y[-1]: continue
                result.add(canonical(x+inverse(y)))
        return result
    def data(self,word):
        verts=[self.s[word[0]]]+[self.t[a] for a in word]
        action={}
        run=0
        for i,a in enumerate(word):
            assert self.s[a]==verts[i]
            assert i==0 or word[i-1]!=-a
            if i and word[i-1]*a>0:
                run+=1
                if a>0:assert self.g[word[i-1]]==a
                else:assert self.g[-a]==-word[i-1]
            else:run=1
            assert run<=self.L[abs(a)]
            if a>0:action[i,a]=i+1
            else:action[i+1,-a]=i
        peaks=[i for i in range(len(verts)) if (not i or word[i-1]<0) and (i==len(word) or word[i]>0)]
        valleys=[i for i in range(len(verts)) if (not i or word[i-1]>0) and (i==len(word) or word[i]<0)]
        return verts,action,peaks,valleys
    def generated(self,word,check=True):
        """Compute the trace on top for all homomorphisms by identifying coefficients.
        The relation matrices identify variables or kill them.  No division.
        """
        vertices,action,peaks,valleys=self.data(word)
        pos=defaultdict(list)
        for i,v in enumerate(vertices):
            pos[v].append(i)
        projections=[]
        maps=[]
        targets={self.s[a] for i in peaks for a in self.inc[vertices[i]]}
        for target in targets:
            a,b=self.out[target]
            var=[(j,i) for j,c in enumerate((a,b)) for i in pos[self.t[c]]]
            def walk(st,path):
                for c in path:
                    st=action.get((st,c))
                    if st==None:break
                return st
            rows=defaultdict(list)
            for j,i in var:
                c=(a,b)[j]
                for eq,path in [(j,(self.f[c],)),(1-j,self.U[c])]:
                    l=walk(i,path)
                    if l is not None:rows[eq,l].append((j,i))
            union={x:x for x in var+[None]}
            def root(a):
                while union[a]!=a:
                    a=union[a]
                return a
            for row in rows.values():
                assert len(row)<=2
                union[root(row[0])]=root(row[1]) if len(row)>1 else root(None)
            projs=defaultdict(list)
            for j,i in var:
                if i in peaks and root((j,i))!=root(None):
                    projs[root((j,i)),j].append(peaks.index(i))
            maps+=list(set(x for x,j in projs))
            for key,inds in projs.items():
                projections.append(inds)
        if check:assert len(maps)<=int(word[0]>0)+int(word[-1]<0)
        # Rows have at most two nonzero entries (a single incoming state per arrow).
        # The mod-2 and rational tests need not be assumed to agree.
        assert all(sum(i in p for p in projections)<=2 for i in range(len(peaks)))
        covered=set()
        while True:
            old=len(covered)
            for p in projections:
                left=set(p)-covered
                if len(left)==1:covered.update(left)
            if old==len(covered):break
        if len(covered)==len(peaks):return True
        # No cycles with odd determinant for the two possible terminal paths.
        return False
    def check(self):
        cand=self.candidates()
        words={w for w in cand if self.generated(w)}
        counts=Counter(len(self.data(w)[2]) for w in words)
        dims=Counter(len(w)+1 for w in words)
        full=len(words)+3*self.n
        print("n",self.n,"candidates",len(cand),"generated",len(words),
              "peak profile",dict(counts),"dims",dict(sorted(dims.items())),"all",full)
        return words

def inverse(seq):
    return tuple(-a for a in reversed(seq))
def canonical(seq):
    return min(seq,inverse(seq))
if __name__=="__main__":
    for word,q in [('AA',1),('BB',1),('AA',2),('BB',2),('AA',4)]:
        A=Surface(word,q); A.check()

