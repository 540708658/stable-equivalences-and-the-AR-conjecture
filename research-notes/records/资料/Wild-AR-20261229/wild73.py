from itertools import product

def scalar(x,y):
    return sum(a*b for a,b in zip(x,y))

def datum(L,i,a):
    t=[int(a==-1 and j==i) for j in range(L)]
    s=[int(a==0 and j==i) for j in range(L)]
    n=[[0]*L for _ in t]
    m=[[0]*L for _ in t]
    h=[0]*L
    if a>0:
        n[i][a]=1
        m[(i+a)%L][a]=1
        for j in range(1,a):
            h[(i+j)%L]+=1
    for u in range(L):
        n[u][0]=t[u]-sum(n[u])
        m[u][0]=s[u]-sum(m[u])
    return t,s,n,m,h,(i,a)

def term(L,X,Y):
    t,s,n,m,h,(i,a)=X
    T,S,N,M,H,(j,b)=Y
    E=scalar(t,T)+scalar(s,S)
    A=E-scalar(s,T)
    w=scalar(t,S)
    for p in range(L):
        E-=n[p][0]*M[(p+1)%L][0]
        A+=(t[p]+h[p])*(H[p]+S[p]-H[(p+1)%L]-S[(p+1)%L])
        for q in range(L):
            E-=n[p][q]*sum(N[p][q+1:])+m[p][q]*sum(M[p][:q])
            if q>0:
                E-=n[p][q]*N[p][q]
                w+=m[p][q]*sum(N[p][L-q+1:])
    return E,A,w

def test(L):
    data=[datum(L,i,a) for i,a in product(range(L),range(-1,L))]
    values=set()
    count=0
    for X,Y in product(data,data):
        e,f,w=term(L,X,Y)
        _,_,v=term(L,Y,X)
        i,a=X[-1]
        j,b=Y[-1]
        p=(i-j)%L
        q=(j-i)%L
        c=int(0<p<b<p+a<L)-int(0<q<a<q+b<L)
        z=e-f+w-v
        if c or z:
            values.add((c,z))
            if c!=-z:
                print("failure",L,X[-1],Y[-1],e,f,w,v)
                return
        count+=1
    print(L,count,sorted(values))

for L in range(2,10):
    test(L)
