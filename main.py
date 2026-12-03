import json,os,sys
W=12
P=[i for i in range(24,120) if 1<i%12<10 and 1<i//12<10]
D=(13,11,-11,-13)
F=((-13,-11),(11,13))
B=16000
T={}
n=[0]
Q=0
QL=40
KQ=185
AD=4
CT=18
HG=6
L={'.':0,'b':1,'B':2,'w':-1,'W':-2}
def zt():
 b=[9]*144
 for i in range(24,120,12):b[i+2:i+10]=[0]*8
 return b
def gen(b,s):
 C=[]
 def f(bb,v,i,p,o):
  j=0
  for d in(D if abs(v)>1 else F[s<0]):
   m=i+d;t=i+2*d
   if bb[m]*s<0 and not bb[t]:
    b2=bb[:];b2[i]=0;b2[m]=0;b2[t]=v
    q=p+[t];j=1
    if abs(v)<2 and t//W in(2,9):C.append((o,q,1))
    else:f(b2,v,t,q,o)
  if p and not j:C.append((o,p,1))
 for i in P:
  v=b[i]
  if 0<v*s<3:f(b,v,i,[],i)
 if C:return C
 Q=[]
 for i in P:
  v=b[i]
  if 0<v*s<3:
   for d in(F[s<0]if abs(v)<2 else D):
    if not b[i+d]:Q.append((i,[i+d],0))
 return Q
def hm(b,s):
 for i in P:
  v=b[i]
  if 0<v*s<3:
   for d in(D if abs(v)>1 else F[s<0]):
    if b[i+d]*s<0 and not b[i+2*d]:return 1
 for i in P:
  v=b[i]
  if 0<v*s<3:
   for d in(F[s<0] if abs(v)<2 else D):
    if not b[i+d]:return 1
 return 0
def ap(b,m):
 i,p,c=m
 b=b[:];v=b[i];b[i]=0;f=i
 for j in p:
  if c:b[(f+j)//2]=0
  f=j
 b[f]=v*2 if abs(v)<2 and f//W in(2,9) else v
 return b
def ev(b,s,q):
 c=CT*(1+(q>32));z=0
 for i in P:
  v=b[i]
  if v and v<3:
   a=abs(v);r=i//W-2
   p=KQ if a>1 else 100+(7-r if v>0 else r)*AD
   if 3<i%W<8:p+=2
   for d in(D if a>1 else F[v<0]):
    m=b[i+d]
    if not m:p+=1
    elif m*v<0:
     if not b[i+2*d]:p+=c
     if not b[i-d]:p-=HG
   z+=p if v>0 else -p
 return z if s>0 else -z
class E(Exception):pass
def ne(b,s,d,a,be,q):
 n[0]+=1
 if n[0]>B:raise E
 k=tuple(b),s,q
 t=T.get(k)
 if t:
  if t[0]>=d:
   if t[1]==0:return t[2]
   if t[1]>0:a=max(a,t[2])
   else:be=min(be,t[2])
   if a>=be:return t[2]
 if q>=QL or d<1:
  if not hm(b,s):return -9999
  return 0 if q>=QL else ev(b,s,q)
 ms=gen(b,s)
 if not ms:return -9999
 if t and t[3] in ms:
  ms.remove(t[3]);ms.insert(0,t[3])
 a0=a;bm=ms[0]
 for m in ms:
  v=-ne(ap(b,m),-s,d-1,-be,-a,q if m[2] else q+1)
  if v>a:a=v;bm=m
  if a>=be:break
 f=0 if a0<a<be else(1 if a>=be else 2)
 T[k]=(d,f,a,bm)
 return a
def best(b,s):
 ms=gen(b,s)
 if not ms:return
 if len(ms)==1:return ms[0]
 T.clear();n[0]=0;r=ms[0]
 for d in range(1,60):
  try:ne(b,s,d,-9e9,9e9,Q)
  except E:break
  t=T.get((tuple(b),s,Q))
  if t:r=t[3]
 return r
def sq(i):return chr(97+i%W-2)+str(10-i//W)
def cel(q):return(10-int(q[1]))*W+ord(q[0])-95
def mv(m):return sq(m[0])+''.join(map(sq,m[1]))
def bd(p):
 p=p.split();b=zt()
 for i,c in enumerate(p[0]):
  b[(9-i//4)*W+(i%4)*2+i//4%2+2]=L[c]
 return b,int(p[2])
def pv(t):
 p=[cel(t[i:i+2]) for i in range(0,len(t),2)]
 return p[0],p[1:],len(p)>2
def pick(b,s,lm):
 m=best(b,s)
 if m and mv(m) in lm:return mv(m)
 v=-9e9;r=lm[0]
 for t in lm:
  z=ev(ap(b,pv(t)),s,Q)
  if z>v:v=z;r=t
 return r
U=os.environ.get("MAKEFUN_ENV_URL")
def mn():
 global Q
 if U:
  import urllib.request
  def post(p,d):
   r=urllib.request.Request(U+p,json.dumps(d).encode(),{"content-type":"application/json"})
   return json.load(urllib.request.urlopen(r))
  g=post("/game",{})
  while g["status"]!="done":
   while g["status"]=="your_move":
    b,q=bd(g["position"]);Q=q
    g=post("/move",{"game":g["game"],"move":pick(b,1 if g["position"].split()[1]=="b" else -1,g["legal_moves"])})
   g=post("/game",{})
  return
 for l in sys.stdin:
  p=l.split()
  if len(p)<3:continue
  s=1 if p[0][0]=='b' else -1
  Q=int(p[3]) if len(p)>3 else 0
  b=zt()
  for w,val in((p[1],1),(p[2],-1)):
   for q in w.split(','):
    if q:b[cel(q[-2:])]=val*(2 if q[0]=='K' else 1)
  m=best(b,s)
  if m:print(mv(m))
if __name__=="__main__":mn()