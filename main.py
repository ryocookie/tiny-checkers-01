import json,os,sys
from urllib.request import Request,urlopen
S=[];J=[];M={}
for i in range(32):
 r,k=divmod(i,4);f=2*k+r%2;s=[];j=[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+f2//2;r3,f3=r2+dr,f2+df
   l=r3*4+f3//2 if 0<=r3<8 and 0<=f3<8 else -1
   s.append(m);j.append(l)
   if l>=0:M[i,l]=m
  else:s.append(-1);j.append(-1)
 S.append(s);J.append(j)
D=((),(2,3),(0,1,2,3),(0,1),(0,1,2,3))
FO=((3,4),(1,2));MI=((1,2),(3,4));LA=(0,7,0,0,0);VA=(0,100,200,-100,-200)
MP=[];KP=[]
for i in range(32):
 r,k=divmod(i,4);f=2*k+r%2
 MP.append((0,2,4,7,11,16,23,0)[r]+(3 if 2<=f<=5 else -3 if f in(0,7) else 0)+5*(r==0))
 KP.append(int(6-abs(f-3.5)-abs(r-3.5))*2)
PS=(None,tuple(MP),tuple(KP),tuple(-MP[31-i] for i in range(32)),tuple(-KP[31-i] for i in range(32)))
PV=tuple(VA[p]+PS[p][i] if p else 0 for p in range(5) for i in range(32))
def CF(b,i,p,pa,o,fo):
 f=False
 for d in D[p]:
  m=S[i][d];l=J[i][d]
  if l>=0 and b[m] in fo and b[l]==0:
   t=b[m];b[m]=0;b[i]=0;b[l]=p;pa.append(l)
   if p%2 and l//4==LA[p]:o.append(tuple(pa))
   elif not CF(b,l,p,pa,o,fo):o.append(tuple(pa))
   pa.pop();b[m]=t;b[i]=p;b[l]=0;f=True
 return f
def GM(b,s):
 mi=MI[s];c=[];pa=[]
 for i in range(32):
  p=b[i]
  if p in mi:pa.append(i);CF(b,i,p,pa,c,FO[s]);pa.pop()
 if c:return c
 o=[]
 for i in range(32):
  p=b[i]
  if p in mi:
   for d in D[p]:
    t=S[i][d]
    if t>=0 and b[t]==0:o.append((i,t))
 return o
E=0
def AP(b,mv):
 global E
 p=b[mv[0]];b[mv[0]]=0;E-=PV[p*32+mv[0]];tk=[]
 for a,z in zip(mv,mv[1:]):
  if abs(a//4-z//4)==2:
   m=M[a,z];t=b[m];tk.append((m,t));b[m]=0;E-=PV[t*32+m]
 e=mv[-1];q=p
 if p==1 and e//4==7:q=2
 elif p==3 and e//4==0:q=4
 b[e]=q;E+=PV[q*32+e];return tk,p
def UN(b,mv,rc):
 global E
 tk,p=rc;e=mv[-1];E-=PV[b[e]*32+e];b[e]=0;b[mv[0]]=p;E+=PV[p*32+mv[0]]
 for m,t in tk:b[m]=t;E+=PV[t*32+m]
CAP=16000;N=0;TT={}
def SE(b,s,dp,a,bt,nc,pl):
 global N
 N+=1
 if nc>=40:return 0
 ms=GM(b,s)
 if not ms:return -100000+pl
 f=ms[0]
 if dp<=0 and abs(f[0]//4-f[1]//4)==1:return E if s==0 else -E
 k=(bytes(b),s);en=TT.get(k);tm=None
 if en:
  ed,ev,ef,tm=en
  if ed>=dp and pl>0:
   if ef==0:return ev
   if ef==1:a=max(a,ev)
   else:bt=min(bt,ev)
   if a>=bt:return ev
 def mk(mv):
  v=len(mv)
  if abs(mv[0]//4-mv[1]//4)==2:v+=abs(VA[b[M[mv[0],mv[1]]]])//50
  return (mv==tm,v)
 ms.sort(key=mk,reverse=True)
 bs=-10**9;bm=ms[0];aa=a
 for mv in ms:
  rc=AP(b,mv);ic=bool(rc[0]);nd=dp-1 if not ic else dp
  v=-SE(b,1-s,nd,-bt,-aa,0 if ic else nc+1,pl+1);UN(b,mv,rc)
  if v>bs:bs,bm=v,mv
  if v>aa:aa=v
  if aa>=bt or N>CAP:break
 if pl>0:TT[k]=(dp,bs,0 if a<bs<bt else 1 if bs>=bt else 2,bm)
 return bs
def RT(b,s,dp,nc):
 ms=GM(b,s);en=TT.get((bytes(b),s))
 if en and en[3] in ms:ms.remove(en[3]);ms.insert(0,en[3])
 bs=-10**9;bm=ms[0];a=-10**9;dn=True
 for mv in ms:
  rc=AP(b,mv);ic=bool(rc[0]);nd=dp-1 if not ic else dp
  v=-SE(b,1-s,nd,-10**9,-a,0 if ic else nc+1,1);UN(b,mv,rc)
  if v>bs:bs,bm=v,mv
  if v>a:a=v
  if N>CAP:dn=False;break
 TT[(bytes(b),s)]=(dp,bs,0,bm);return bs,bm,dn
def CH(b,s,nc):
 global E,N
 ms=GM(b,s)
 if len(ms)==1:return ms[0]
 E=sum(PV[b[i]*32+i] for i in range(32) if b[i]);N=0;bs=ms[0]
 for dp in range(1,64):
  _,mv,dn=RT(b,s,dp,nc)
  if dn:bs=mv
  if N>CAP:break
 return bs
def SN(i):
 r,k=divmod(i,4);return chr(97+2*k+r%2)+str(r+1)
def MS(mv):return "".join(SN(i) for i in mv)
def PA(pos):
 t=pos.split();cv={".":0,"b":1,"B":2,"w":3,"W":4}
 return [cv[c] for c in t[0]],t[1]=="w",int(t[2])
def GF(legal):
 return max(legal,key=lambda m:(abs(int(m[1])-int(m[3]))==2,len(m)))
U0=os.environ["MAKEFUN_ENV_URL"]
def POST(pa,bo):
 rq=Request(U0+pa,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with urlopen(rq) as rs:return json.load(rs)
while True:
 g=POST("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,nc=PA(g["position"]);mv=MS(CH(b,s,nc))
  if mv not in g["legal_moves"]:mv=GF(g["legal_moves"])
  g=POST("/move",{"game":g["game"],"move":mv})
