import os,json,urllib.request as r
N=[]
for i in range(32):
 q=i//4;N.append(chr(97+2*(i%4)+(q&1))+str(q+1))
S=[[] for _ in range(32)];J=[[] for _ in range(32)]
for i in range(32):
 q,c=i//4,i%4;f=2*c+(q&1)
 for a in(1,-1):
  for d in(1,-1):
   x,y=q+a,f+d
   if 0<=x<8 and 0<=y<8:
    S[i].append((x*4+y//2,a));u,v=q+2*a,f+2*d
    if 0<=u<8 and 0<=v<8:J[i].append((x*4+y//2,u*4+v//2,a))
def j(b,s,i,p,P,C,o):
 k=abs(p)==2;z=0
 for m,l,a in J[i]:
  if a*s<0 and not k:continue
  q=b[m]
  if q and q*s<0 and not b[l]:
   z=1;b[i]=0;b[l]=p;b[m]=0
   if(p==1 and l>=28)or(p==-1 and l<4):o.append((tuple(P+[l]),tuple(C+[(m,q)])))
   else:j(b,s,l,p,P+[l],C+[(m,q)],o)
   b[i]=p;b[l]=0;b[m]=q
 if not z and len(P)>1:o.append((tuple(P),tuple(C)))
def g(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and p*s>0:j(b,s,i,p,[i],[],o)
 if o:return o
 for i,p in enumerate(b):
  if p and p*s>0:
   k=abs(p)==2
   for t,a in S[i]:
    if a*s<0 and not k:continue
    if not b[t]:o.append(((i,t),()))
 return o
def e(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   q=i>>2;f=2*(i&3)+(q&1);c=8 if 2<=f<=5 and 2<=q<=5 else 0
   if p==1:t+=100+q*8+c
   elif p==-1:t-=100+(7-q)*8+c
   elif p==2:t+=300+c
   else:t-=300+c
 return t*s
def A(b,m):
 P,C=m;a,z=P[0],P[-1];p=b[a];b[a]=0;b[z]=p
 for q,_ in C:b[q]=0
 if p==1 and z>=28:b[z]=2
 elif p==-1 and z<4:b[z]=-2
 return p
def U(b,m,p):
 P,C=m;a,z=P[0],P[-1];b[z]=0;b[a]=p
 for q,v in C:b[q]=v
class X(Exception):pass
I=1000000;M=900000;T={};K={};D=0;B=16000
def O(m,y):
 k=K.get(y);m.sort(key=lambda v:sum(300 if abs(c)==2 else 100 for _,c in v[1])+(500 if k and v[0]==k else 0),reverse=True)
def Q(b,s,a,w,y):
 global D;D+=1
 if D>B:raise X
 t=e(b,s)
 if t>=w:return w
 if t>a:a=t
 if y>40:return a
 m=g(b,s)
 if not m:return -M+y
 c=[v for v in m if v[1]]
 if not c:return a
 O(c,y)
 for v in c:
  p=A(b,v);u=-Q(b,-s,-w,-a,y+1);U(b,v,p)
  if u>a:a=u
  if a>=w:break
 return a
def F(b,s,d,a,w,y):
 global D;D+=1
 if D>B:raise X
 if d<=0:return Q(b,s,a,w,y)
 k=(tuple(b),s);o=a;z=T.get(k);n=None
 if z:
  h,v,l,n=z
  if h>=d:
   if v>800000:v-=y
   elif v<-800000:v+=y
   if l==0:return v
   if l==1 and v>=w:return v
   if l==2 and v<=a:return v
 m=g(b,s)
 if not m:return -M+y
 if n:
  try:m.remove(n);m.insert(0,n)
  except ValueError:pass
 O(m,y);t=-I;f=1
 for v in m:
  p=A(b,v)
  if f:u=-F(b,-s,d-1,-w,-a,y+1);f=0
  else:
   u=-F(b,-s,d-1,-a-1,-a,y+1)
   if a<u<w:u=-F(b,-s,d-1,-w,-a,y+1)
  U(b,v,p)
  if u>t:t=u;n=v
  if t>a:a=t
  if a>=w:K[y]=v[0];break
 v=t
 if v<=o:l=2
 elif v>=w:l=1
 else:l=0
 u=v
 if v>800000:u=v+y
 elif v<-800000:u=v-y
 T[k]=(d,u,l,n)
 return v
def R(b,s,n,G):
 global D,B;B=G;m=g(b,s)
 if len(m)==1:return m[0],0
 D=0;t=m[0];u=-I
 for d in range(2,16):
  try:
   c=None;v=-I;a=-I;f=1
   for w in m:
    p=A(b,w)
    if f:x=-F(b,-s,d-1,-I,I,1);f=0
    else:
     x=-F(b,-s,d-1,-a-1,-a,1)
     if a<x<I:x=-F(b,-s,d-1,-I,-a,1)
    U(b,w,p)
    if x>v:v=x;c=w
    if x>a:a=x
   t=c;u=v;m.remove(c);m.insert(0,c)
  except X:break
 if n>=38 and u<0:
  for w in m:
   if not w[1]:return w,u
 return t,u
V=os.environ.get("MAKEFUN_ENV_URL","http://store:8080")
def P(p,o):
 q=r.Request(V+p,data=json.dumps(o).encode(),headers={"Content-Type":"application/json"})
 with r.urlopen(q) as z:return json.load(z)
def L(t):
 p=t.split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if p[1]=="b" else -1,int(p[2])
def main():
 c=0;l=-1
 while 1:
  d=P("/game",{})
  if d.get("status")=="done":return
  if d.get("status")!="your_move":continue
  if d["game"]!=l:l=d["game"];T.clear();K.clear()
  b,s,n=L(d["position"]);m,_=R(b,s,n,16000 if c<500 else 10000 if c<800 else 6000);c+=1
  try:P("/move",{"game":d["game"],"move":"".join(N[i] for i in m[0])})
  except Exception:
   q=d.get("legal_moves") or []
   if q:
    try:P("/move",{"game":d["game"],"move":q[0]})
    except Exception:pass
if __name__=="__main__":main()
