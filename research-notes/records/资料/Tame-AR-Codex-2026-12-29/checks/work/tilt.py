def cong(verts,rels,new):
 e=verts.split(); X={v:{v:1} for v in e}; X.update(new)
 from collections import Counter
 rr=Counter(rels.split())
 def L(u,v):return rr[u+v]-rr[v+u]
 return {u+v:cc for u in e for v in e if (cc:=sum(X[u][a]*X[v][b]*L(a,b) for a in X[u] for b in X[v]))>0}
def show(verts,rels,new):
 d=cong(verts,rels,new)
 print(' '.join([x if v==1 else x+str(v) for x,v in d.items()]))
P4='a b v z w x','av az vb zb bw bx wa xa'
if __name__=="__main__":
 for k in [0,1]:
  show(*P4,dict(a={'a':-1},v={'v':-1},w={'w':-1},b={'b':1,'v':1,'a':1,'w':k},z={'z':1,'a':1,'w':1}))

