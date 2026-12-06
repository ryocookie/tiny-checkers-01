import json,os,urllib.request as U
R=range(32);a,JU,c=[],[],{}
for i in R:
 r,k=divmod(i,4);f=2*k+(r&1);s,j=[],[]
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  r2,f2=r+dr,f+df
  if 0<=r2<8 and 0<=f2<8:
   m=r2*4+f2//2;r3,f3=r2+dr,f2+df
   l=r3*4+f3//2 if 0<=r3<8 and 0<=f3<8 else -1
   s.append(m);j.append(l)
   if l>=0:c[i,l]=m
  else:s.append(-1);j.append(-1)
 a.append(s);JU.append(j)
D=(0,1,2,3);z=((),(2,3),D,(0,1),D);e=((1,2),(3,4));y=(0,7,0,0,0)
g=(0,100,200,-100,-200);h=[];KP=[]
for i in R:
 r,k=divmod(i,4);f=2*k+(r&1)
 h.append((0,2,4,7,11,16,23,0)[r]+(3 if 2<=f<=5 else-3 if f in(0,7)else 0)+(r==0)*5)
 KP.append(int((3-abs(f-3.5))+(3-abs(r-3.5)))*2)
PST=(0,h,KP,[-x for x in h[::-1]],[-x for x in KP[::-1]])
l=[g[p]+PST[p][i]if p else 0 for p in range(5)for i in R]
def C(B,i,p,path,out):
 found=0;foe=e[p<3]
 for d in z[p]:
  m,l=a[i][d],JU[i][d]
  if l>=0 and B[m]in foe and not B[l]:
   t=B[m];B[m]=B[i]=0;B[l]=p;path.append(l)
   if p%2 and l//4==y[p]:out.append(tuple(path))
   elif not C(B,l,p,path,out):out.append(tuple(path))
   path.pop();B[m]=t;B[i]=p;B[l]=0;found=1
 return found
def G(B,side):
 out=[]
 for i in R:
  if B[i]in e[side]:C(B,i,B[i],[i],out)
 if out:return out
 return[(i,a[i][d])for i in R if B[i]in e[side]for d in z[B[i]]if a[i][d]>=0 and not B[a[i][d]]]
w=0
def A(B,mv):
 global w
 p=B[mv[0]];B[mv[0]]=0;w-=l[p*32+mv[0]];tk=[]
 for a,b in zip(mv,mv[1:]):
  if abs(a//4-b//4)==2:
   m=c[a,b];tk.append((m,B[m]));w-=l[B[m]*32+m];B[m]=0
 e=mv[-1];np=p+1 if p%2 and e//4==y[p]else p
 B[e]=np;w+=l[np*32+e];return tk,p
def u(B,mv,rec):
 global w
 tk,p=rec;e=mv[-1];w-=l[B[e]*32+e];B[e]=0;B[mv[0]]=p;w+=l[p*32+mv[0]]
 for m,t in tk:B[m]=t;w+=l[t*32+m]
n=22000;o=0;p={};q=0
def S(B,side,dep,al,be,ncp,ply):
 global o;o+=1
 if ncp>=40:return 0
 ms=G(B,side)
 if not ms:return ply-100000
 if dep<=0 and abs(ms[0][0]//4-ms[0][1]//4)==1:return(-w if side else w)+2*len(ms)
 key=(bytes(B),side);ent=p.get(key);tm=None
 if ent:
  ed,ev,ef,tm=ent
  if ed>=dep and ply:
   if ef==0:return ev
   if ef==1:al=max(al,ev)
   else:be=min(be,ev)
   if al>=be:return ev
 ms.sort(key=lambda mv:(mv==tm,len(mv)+(abs(g[B[c[mv[0],mv[1]]]])//50
  if abs(mv[0]//4-mv[1]//4)==2 else 0),H[mv[0]][mv[-1]]),reverse=1)
 best=-10**9;bm=ms[0];a=al
 for i,mv in enumerate(ms):
  rec=A(B,mv);cap=bool(rec[0]);d=dep if cap else dep-1;r=i>2 and not cap and dep>2
  v=-S(B,1-side,d-r,-be,-a,0 if cap else ncp+1,ply+1)
  if r and v>a:v=-S(B,1-side,d,-be,-a,ncp+1,ply+1)
  u(B,mv,rec)
  if v>best:best,bm=v,mv
  if v>a:a=v
  if a>=be:
   if not cap:H[mv[0]][mv[-1]]+=dep*dep
   break
  if o>n:break
 if ply and(not ent or dep>=ent[0]):p[key]=(dep,best,0 if al<best<be else 1 if best>=be else 2,bm)
 return best
def T(B,side,dep,ncp):
 ms=G(B,side);ent=p.get((bytes(B),side))
 if ent and ent[3]in ms:ms.remove(ent[3]);ms.insert(0,ent[3])
 best,bv,a=ms[0],-10**9,-10**9;done=1
 for mv in ms:
  rec=A(B,mv);cap=bool(rec[0])
  v=-S(B,1-side,dep if cap else dep-1,-10**9,-a,0 if cap else ncp+1,1)
  u(B,mv,rec)
  if v>bv:bv,best=v,mv
  if v>a:a=v
  if o>n:done=0;break
 p[bytes(B),side]=(dep,bv,0,best);return best,done
def K(B,side,ncp):
 global w,o,H,n,q;H=[[0]*32 for _ in R];n=22000 if q<26e6 else 6000
 if len(p)>4e5:p.clear()
 ms=G(B,side)
 if len(ms)==1:return ms[0]
 w=sum(l[B[i]*32+i]for i in R if B[i]);o=0;best=ms[0]
 for dep in R:
  mv,done=T(B,side,dep,ncp)
  if done:best=mv
  if o>n:break
 q+=o;return best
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
              for i in K(B,ps[1]=="w",int(ps[2])))
   if mv not in g["legal_moves"]:mv=max(g["legal_moves"],key=len)
   g=post("/move",{"game":g["game"],"move":mv})
if __name__=="__main__":main()
