import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[];J=[];Q={}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];j=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  g,k=f+df,r+dr
  if 0<=g<8 and 0<=k<8:
   m=k*4+(g-k%2)//2;s.append((m,dr))
   g2,k2=g+df,k+dr
   if 0<=g2<8 and 0<=k2<8:j.append((m,k2*4+(g2-k2%2)//2,dr))
 S.append(tuple(s));J.append(tuple(j))
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;Q[F[f]+str(r+1)]=i
MID={}
for i in range(32):
 for m,l,dr in J[i]:MID[i*32+l]=m
P=(0,1,1,0,2,2,3,2,3,4,4,5,5,6,6,8,7,8,9,10,9,10,11,12,11,12,13,14,13,15,15,16)
BUD=20000
ND=[0];TT={}
class Out(Exception):pass
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+": HTTP %d %s"%(e.code,e.read().decode(errors="replace")))
def jump(b,i,p,pt,out):
 a=False;fd=1 if p==1 else -1 if p==3 else 0
 for m,l,dr in J[i]:
  q=b[m]
  if q and (p<3)!=(q<3) and not b[l] and(p%2==0 or dr==fd):
   a=True;b[i]=0;b[m]=0;b[l]=p
   if(p==1 and l//4==7)or(p==3 and l//4==0):out.append(pt+(l,))
   else:jump(b,l,p,pt+(l,),out)
   b[i]=p;b[m]=q;b[l]=0
 if not a and len(pt)>1:out.append(pt)
def gen(b,sd):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3)==(sd==0):jump(b,i,p,(i,),c)
 if c:return c
 m=[];fd=1 if sd==0 else -1
 for i,p in enumerate(b):
  if p and (p<3)==(sd==0):
   for t,dr in S[i]:
    if not b[t] and(p%2==0 or dr==fd):m.append((i,t))
 return m
def do(b,mv):
 p=b[mv[0]];b[mv[0]]=0
 for a,c in zip(mv,mv[1:]):
  if abs(a//4-c//4)==2:b[MID[a*32+c]]=0
 if p==1 and mv[-1]//4==7:p=2
 if p==3 and mv[-1]//4==0:p=4
 b[mv[-1]]=p
def ev(b,sd):
 s=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;v=100 if p%2 else 130
   t=P[i] if p<3 else P[31-i]
   v+=t if p%2 else t//2
   s+=v if p<3 else -v
 s+=s*(24-n)//32
 return s if sd==0 else -s
def key(mv):
 c=sum(1 for a,d in zip(mv,mv[1:])if abs(a//4-d//4)==2)
 p=mv[-1]//4
 return(-c,0 if p in(0,7)else 1)
def qs(b,sd,a,be):
 ND[0]+=1
 if ND[0]>BUD:raise Out
 ms=gen(b,sd)
 if not ms:return -10000
 s=ev(b,sd)
 if s>=be:return be
 if s>a:a=s
 if abs(ms[0][0]//4-ms[0][1]//4)==2:
  for mv in sorted(ms,key=key):
   c=b[:];do(c,mv);v=-qs(c,1-sd,-be,-a)
   if v>=be:return be
   if v>a:a=v
 return a
def sr(b,sd,d,a,be):
 ND[0]+=1
 if ND[0]>BUD:raise Out
 if d<=0:return qs(b,sd,a,be)
 k=(tuple(b),sd,d)
 h=TT.get(k)
 if h is not None:return h
 ms=gen(b,sd)
 if not ms:return -10000-d
 best=-99999
 for mv in sorted(ms,key=key):
  c=b[:];do(c,mv);v=-sr(c,1-sd,d-1,-be,-a)
  if v>best:best=v
  if best>a:a=best
  if a>=be:return best
 TT[k]=best
 return best
def choose(pos,legal):
 bd=[0]*32;flds=pos.split()
 for i,ch in enumerate(flds[0]):
  bd[i]={"b":1,"B":2,"w":3,"W":4}.get(ch,0)
 sd=0 if flds[1]=="b" else 1
 ms=[]
 for m in legal:
  ms.append(tuple(Q[m[i:i+2]]for i in range(0,len(m),2)))
 if len(ms)==1:return legal[0]
 ND[0]=0;TT.clear();best=ms[0]
 for d in range(1,13):
  try:
   cur=None;bv=-99999;a=-99999
   for mv in sorted(ms,key=key):
    c=bd[:];do(c,mv);v=-sr(c,1-sd,d-1,-99999,-a)
    if v>bv:bv=v;cur=mv
    if v>a:a=v
   if cur is not None:best=cur
  except Out:break
  if ND[0]>BUD:break
 return "".join(F[i%4*2+(i//4)%2]+str(i//4+1)for i in best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print("game %s: %s by %s"%(g["game"],g["outcome"],g["reason"]),file=sys.stderr)
print("done: %s won, %s drawn, %s lost"%(g.get("wins"),g.get("draws"),g.get("losses")),file=sys.stderr)
