import json,os,random
import urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL")
G=random.Random(os.getenv("MAKEFUN_TRIAL_SEED","1"))
Q=lambda r,f:r*4+f//2 if-1<r<8 and-1<f<8 else-1
K=[i//4 for i in range(32)]
L=[(i%4)*2+K[i]%2 for i in range(32)]
S=[[Q(K[s]+(1,1,-1,-1)[d],L[s]+(-1,1,-1,1)[d])for d in range(4)]for s in range(32)]
J=[[S[S[s][d]][d]if S[s][d]>=0 else-1 for d in range(4)]for s in range(32)]
M=[ord(c)-66 for c in "AJFJBBBACGGDFIIEHLLIMPPLQRRRBBBA"]
P=[(min(L[s],7-L[s])+min(K[s],7-K[s]))*3-6 for s in range(32)]
V={"b":1,"B":2,"w":-1,"W":-2}
Z=[[G.getrandbits(64)for _ in range(5)]for __ in range(32)]
D=G.getrandbits(64)
T={};N=0;W=10**5
class X(Exception):pass
def ds(p,w):return range(4)if abs(p)==2 else(0,1)if w>0 else(2,3)
def cr(p,t):return p==1 and K[t]==7 or p==-1 and K[t]==0
def j(b,a,s,p,d,c,o):
 y=0
 for e in d:
  t=J[s][e]
  if t<0 or b[t]:continue
  m=S[s][e];q=b[m]
  if q==0 or q*p>0:continue
  y=1;b[m]=0;b[s]=0;b[t]=p
  if cr(p,t):o.append((a,t,c|1<<m,1))
  else:j(b,a,t,p,d,c|1<<m,o)
  b[m]=q;b[s]=p;b[t]=0
 if not y and c:o.append((a,s,c,0))
def g(b,w):
 o=[]
 for s,p in enumerate(b):
  if p*w>0:j(b,s,s,p,ds(p,w),0,o)
 if o:return list({m[:3]:m for m in o}.values())
 r=[]
 for s,p in enumerate(b):
  if p*w<=0:continue
  for e in ds(p,w):
   t=S[s][e]
   if t>=0 and b[t]==0:r.append((s,t,0,cr(p,t)))
 return r
def ap(b,m):
 s,t,c,k=m;n=b[:];p=n[s];n[s]=0
 while c:
  l=c&-c;n[l.bit_length()-1]=0;c^=l
 n[t]=p if not k else 2 if p>0 else-2
 return n
def ev(b,w,c):
 s=a=n=0
 for q,p in enumerate(b):
  if p:
   n+=1;u=1 if p>0 else-1;t=q if p>0 else 31-q
   v=100+M[t]if abs(p)==1 else 300+P[t]
   s+=u*v;a+=u*(100 if abs(p)==1 else 300)
 s+=a*(24-n)//96
 return w*(s-((s>0)-(s<0))*c)
def hh(b,w):
 h=D*(w>0)
 for q,p in enumerate(b):
  if p:h^=Z[q][p+2]
 return h
def H(h,b,m):
 s,t,c,k=m;p=b[s];h^=Z[s][p+2]^D
 n=2 if p>0 else-2 if k else p
 h^=Z[t][n+2]
 while c:
  l=c&-c;q=l.bit_length()-1;h^=Z[q][b[q]+2];c^=l
 return h
def od(ms,b,t):
 def k(m):
  v=200*m[3];c=m[2]
  while c:
   l=c&-c;v+=300 if abs(b[l.bit_length()-1])==2 else 100;c^=l
  return-v
 r=sorted(ms,key=k)
 return[t]+[x for x in r if x!=t]if t in r else r
def ng(b,w,d,a,e,h,c,p,y,q):
 global N
 N+=1
 if N>20000:raise X
 if c>=40 or p>=400:return 0
 t=T.get(h^c*2654435761);oa=a;oe=e
 if t and t[0]>=d:
  if t[1]==0:return t[2]
  a=max(a,t[2])if t[1]==1 else a
  e=min(e,t[2])if t[1]==2 else e
  if a>=e:return t[2]
 if d<=0:
  m=g(b,w)
  if not m:return-W+y
  if not m[0][2]:return ev(b,w,c)
  if q>12:return a
  for x in od(m,b,None):
   v=-ng(ap(b,x),-w,0,-e,-a,H(h,b,x),0 if x[2] else c+1,p+1,y+1,q+1)
   a=max(a,v)
   if a>=e:break
  return a
 m=g(b,w)
 if not m:return-W+y
 bm=t[3]if t else None;bs=-W
 for x in od(m,b,bm):
  v=-ng(ap(b,x),-w,d-1,-e,-a,H(h,b,x),0 if x[2] else c+1,p+1,y+1,q)
  if v>bs:bs=v;bm=x
  a=max(a,v)
  if a>=e:break
 T[h^c*2654435761]=(d,2 if bs<=oa else 1 if bs>=oe else 0,bs,bm)
 return bs
def tr(v):
 f="abcdefgh".index
 q=[(f(v[i]),int(v[i+1])-1)for i in range(0,len(v),2)]
 c=0
 for (a,b),(d,e) in zip(q,q[1:]):
  if abs(e-b)==2:c|=1<<((b+e)//2*4+(a+d)//4)
 return(q[0][1]*4+q[0][0]//2,q[-1][1]*4+q[-1][0]//2,c)
def cs(po,lg,pl):
 if len(lg)==1:return lg[0]
 b=[V.get(c,0)for c in po.split()[0]]
 _,s2,nc=po.split();w=1 if s2=="b" else-1;nc=int(nc);h=hh(b,w)
 rt=[]
 for v in lg:
  s0,s1,cp=tr(v);p=b[s0]
  rt.append((v,(s0,s1,cp,cr(p,s1))))
 global N
 N=0;T.clear()if len(T)>150000 else 0;bs=rt[0][0];d=0
 while d<24:
  d+=1
  try:
   bv=-W;bb=None;a=-W
   for v,m in rt:
    x=-ng(ap(b,m),-w,d-1,-W,-a,H(h,b,m),0 if m[2] else nc+1,pl+1,1,0)
    if x>bv:bv=x;bb=v
    a=max(a,x)
   bs=bb
  except X:break
 return bs
def post(p,bo):
 r=u.Request(E+p,json.dumps(bo).encode())
 try:
  with u.urlopen(r) as s:return json.load(s)
 except u.HTTPError as e:raise SystemExit(f"{p}:{e.code}")
while True:
 y=post("/game",{})
 if y["status"]=="done":break
 while y["status"]=="your_move":
  try:mv=cs(y["position"],y["legal_moves"],y["plies"])
  except Exception:mv=y["legal_moves"][0]
  y=post("/move",{"game":y["game"],"move":mv})
