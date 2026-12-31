"""Smith factors and components for the putative 2n-element detecting family."""
from collections import Counter, defaultdict
from independent import certified_smith, sew

def verify(w,smith=True):
    f,g=sew(w)
    V=list(dict.fromkeys(x for a in f for x in a))
    place={x:j for j,x in enumerate(V)}
    n=len(V)
    Q=[[0]*n for _ in V];D=[[0]*n for _ in V]
    for a in f:
        for i,x in enumerate(a):
            Q[place[x]][place[a[(i+1)%len(a)]]]+=1
    for c in g:
        for i,(a,b) in enumerate(c):
            r,s=c[(i+2)%len(c)]
            D[place[f[a][b]]][place[f[r][s]]]+=1
    assert all(sum(r)==2 for r in D)
    assert all(sum(c)==2 for c in zip(*D))
    nb=defaultdict(set)
    for i,row in enumerate(D):
        for j,a in enumerate(row):
            if a:
                nb[i].add(j+n);nb[j+n].add(i)
    lengths=[]
    while nb:
        stack={next(iter(nb))};k=0
        while stack:
            i=stack.pop();k+=1
            stack.update(j for j in nb.pop(i) if j in nb)
        assert k%2==0
        lengths.append(k//2)
    lengths.sort()
    predicted=Counter({1:2*n-len(lengths)})
    predicted.update(2*(l%2) for l in lengths)
    if smith:
        T=[list(v) for v in zip(*Q)]
        I=[[int(i==j) for j in range(n)] for i in range(n)]
        for i,row in enumerate(Q):
            for j,x in enumerate(row):
                assert sum(row[k]*Q[k][j] for k in range(n))-T[i][j]==D[i][j]
        for left,right in ((T+I,Q+T),(Q+T,I+Q)):
            matrix=[a+b for a,b in zip(left,right)]
            assert Counter(certified_smith(matrix))==predicted
    return n,lengths,predicted

if __name__=='__main__':
    for w in ['AA','BB','HH','HA','AB','AAAAAA','AH'*5,'H'*10]:
        n,c,d=verify(w)
        print(w,n,c,d,'additional rows >=',(2*len(c)+2)//3)
    for j in range(1,41):
        n,c,d=verify('H'*j,False)
        assert c.count(1)>=j-1
        n,c,d=verify('AH'*j,False)
        assert c.count(2)>=j-1
    print('Checked repeated H and AH up to 40.')

