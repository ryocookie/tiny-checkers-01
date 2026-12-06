# Tiny Checkers: 8x8 English draughts in 4 KB (make.fun). Alpha-beta + TT,
# node-capped iterative deepening, deterministic. MIT license.
import json,os,urllib.request as U
R=range(32);ST,JU,MID=[],[],{}
for i in R:
 r,k=divmod(i,4);f=2*k+(r&1);s,j=[],[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+f2//2;r3,f3=r2+dr,f2+df
   l=r3*4+f3//2 if 0<=r3<8 and 0<=f3<8 else -1
   s.append(m);j.append(l)
   if l>=0:MID[i,l]=m
  else:s.append(-1);j.append(-1)
 ST.append(s);JU.append(j)
DIR=((),(2,3),(0,1,2,3),(0,1),(0,1,2,3));MINE=((1,2),(3,4));LAST=(0,7,0,0,0)
VAL=(0,100,200,-100,-200);MP=[];KP=[]
for i in R:
 r,k=divmod(i,4);f=2*k+(r&1)
 MP.append((0,2,4,7,11,16,23,0)[r]+(3 if 2<=f<=5 else-3 if f in(0,7)else 0)+(r==0)*5)
 KP.append(int((3-abs(f-3.5))+(3-abs(r-3.5)))*2)
PST=(0,MP,KP,[-MP[31-i]for i in R],[-KP[31-i]for i in R])
PV=[VAL[p]+PST[p][i]if p else 0 for p in range(5)for i in R]
def caps(B,i,p,path,out):
 found=0;foe=MINE[p<3]
 for d in DIR[p]:
  m,l=ST[i][d],JU[i][d]
  if l>=0 and B[m]in foe and not B[l]:
   t=B[m];B[m]=B[i]=0;B[l]=p;path.append(l)
   if p%2 and l//4==LAST[p]:out.append(tuple(path))
   elif not caps(B,l,p,path,out):out.append(tuple(path))
   path.pop();B[m]=t;B[i]=p;B[l]=0;found=1
 return found
def gen(B,side):
 out=[]
 for i in R:
  if B[i]in MINE[side]:caps(B,i,B[i],[i],out)
 if out:return out
 return[(i,ST[i][d])for i in R if B[i]in MINE[side]for d in DIR[B[i]]if ST[i][d]>=0 and not B[ST[i][d]]]
EV=0
def apply(B,mv):
 global EV
 p=B[mv[0]];B[mv[0]]=0;EV-=PV[p*32+mv[0]];tk=[]
 for a,b in zip(mv,mv[1:]):
  if abs(a//4-b//4)==2:
   m=MID[a,b];tk.append((m,B[m]));EV-=PV[B[m]*32+m];B[m]=0
 e=mv[-1];np=p+1 if p%2 and e//4==LAST[p]else p
 B[e]=np;EV+=PV[np*32+e];return tk,p
def undo(B,mv,rec):
 global EV
 tk,p=rec;e=mv[-1];EV-=PV[B[e]*32+e];B[e]=0;B[mv[0]]=p;EV+=PV[p*32+mv[0]]
 for m,t in tk:B[m]=t;EV+=PV[t*32+m]
CAP=16000;nodes=0;TT={}
def search(B,side,dep,al,be,ncp,ply):
 global nodes;nodes+=1
 if ncp>=40:return 0
 ms=gen(B,side)
 if not ms:return ply-100000
 if dep<=0 and abs(ms[0][0]//4-ms[0][1]//4)==1:return-EV if side else EV
 key=(bytes(B),side);ent=TT.get(key);tm=None
 if ent:
  ed,ev,ef,tm=ent
  if ed>=dep and ply:
   if ef==0:return ev
   if ef==1:al=max(al,ev)
   else:be=min(be,ev)
   if al>=be:return ev
 ms.sort(key=lambda mv:(mv==tm,len(mv)+(abs(VAL[B[MID[mv[0],mv[1]]]])//50
  if abs(mv[0]//4-mv[1]//4)==2 else 0)),reverse=1);best=-10**9;bm=ms[0];a=al
 for mv in ms:
  rec=apply(B,mv);cap=bool(rec[0])
  v=-search(B,1-side,dep if cap else dep-1,-be,-a,0 if cap else ncp+1,ply+1)
  undo(B,mv,rec)
  if v>best:best,bm=v,mv
  if v>a:a=v
  if a>=be or nodes>CAP:break
 if ply:TT[key]=(dep,best,0 if al<best<be else 1 if best>=be else 2,bm)
 return best
def root(B,side,dep,ncp):
 ms=gen(B,side);ent=TT.get((bytes(B),side))
 if ent and ent[3]in ms:ms.remove(ent[3]);ms.insert(0,ent[3])
 best,bv,a=ms[0],-10**9,-10**9;done=1
 for mv in ms:
  rec=apply(B,mv);cap=bool(rec[0])
  v=-search(B,1-side,dep if cap else dep-1,-10**9,-a,0 if cap else ncp+1,1)
  undo(B,mv,rec)
  if v>bv:bv,best=v,mv
  if v>a:a=v
  if nodes>CAP:done=0;break
 TT[bytes(B),side]=(dep,bv,0,best);return best,done
def choose(B,side,ncp):
 global EV,nodes
 ms=gen(B,side)
 if len(ms)==1:return ms[0]
 EV=sum(PV[B[i]*32+i]for i in R if B[i]);nodes=0;best=ms[0]
 for dep in range(1,64):
  mv,done=root(B,side,dep,ncp)
  if done:best=mv
  if nodes>CAP:break
 return best
def main():
 env=os.environ["MAKEFUN_ENV_URL"]
 def post(path,body):
  req=U.Request(env+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
  with U.urlopen(req)as r:return json.load(r)
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   ps=g["position"].split();B=[".bBwW".index(c)for c in ps[0]]
   mv="".join("abcdefgh"[2*(i%4)+(i//4&1)]+str(i//4+1)
              for i in choose(B,ps[1]=="w",int(ps[2])))
   if mv not in g["legal_moves"]:mv=max(g["legal_moves"],key=len)
   g=post("/move",{"game":g["game"],"move":mv})
if __name__=="__main__":main()
