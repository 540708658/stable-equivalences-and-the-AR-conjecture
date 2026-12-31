"""Integer tables of local endpoint maps for the five-point part."""
import numpy as np
I=range(1,4)
a=lambda i:'a'+str(i)
b=lambda i:'b'+str(i)
c=lambda i:'c'+str(i)
d=lambda i:'d'+str(i)
Y=['a0',*(a(i) for i in I),'a*',*(d(i) for i in I),*(b(i) for i in I),'b*','c0',*(c(i) for i in I),'cp']
base=['a0','d1','d2','d3','c0']
def M(r,s):return np.zeros((r,s),dtype=int)
def col(*ls):
    v=np.zeros(17,dtype=int)
    for z in ls:v[Y.index(z)]+=1
    return v
L=np.stack([col(x) for x in base],axis=1)
R=M(17,17)
def F(x,*ls):R[:,Y.index(x)]=col(*ls)
F('a0','b*')
F('a*','b1','b2','b3','c0')
F('b*','cp','a0')
F('cp','d1','d2','d3')
F('c0','a*')
for i in I:
    F(a(i),b(i),'c0')
    F(d(i),c(i))
    F(b(i),'a0')
    F(c(i),a(i),d(i))
S=np.stack([col('a0','a1','a2','a3','a*','a*'),*(col(d(i),b(i),'b*') for i in I),col('c0','c1','c2','c3','cp')])
T=S@R
G=np.eye(17,dtype=int)
def Hom(x,y,n=1):G[Y.index(x),Y.index(y)]=n
for i in I:
    Hom(a(i),'a*')
    Hom(a(i),'a0')
    Hom(b(i),'b*')
    Hom(b(i),d(i))
    Hom('b*',d(i))
    Hom('cp',c(i))
    Hom(c(i),'c0')
    Hom(a(i),c(i))
    Hom(a(i),'cp')
    Hom('a*',c(i))
    Hom('a0',c(i))
    for j in I:
        if j!=i:
            Hom(d(i),a(j))
            Hom(c(i),b(j))
    Hom(d(i),'a*')
    Hom('b*',a(i))
    Hom('c0',b(i))
    Hom(c(i),'b*')
Hom('a*','a0',2)
Hom('cp','c0')
Hom('a0','cp',2)
Hom('a*','cp',3)
Hom('b*','a*')
Hom('c0','b*',2)
def pair(w):
    # vectors (t,u), with extra pure top t-Tu
    X=np.block([[np.eye(5,dtype=int),-T-w@S],[M(17,5),G]])
    # previous u=vector of Y; U at next step is F(u)+L(t-Tu)
    u=np.block([[L,R-L@T]])
    O=np.vstack([T@u+np.hstack([w,-S]),u])
    return X,O
if __name__=='__main__':
    print('labels',Y)
    print('S',S,'T',T,'G',G,sep='\n')
    rank=np.linalg.matrix_rank
    X,O=pair(np.eye(5,dtype=int)*3)
    print('ranks',rank(G),rank(R),rank(O),rank(X),rank(X@O-X.T),rank(O.T@X@O-X))
    print('asym',X@O-X.T)
    print('igen',np.linalg.eigvals(O).round(3))
