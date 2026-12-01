import os,json
from http.client import HTTPConnection as C
NM=['abcdefgh'[2*(i%4)+(i//4&1)]+str(i//4+1)for i in range(32)]
ST=[[]for _ in range(32)];JP=[[]for _ in range(32)]
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,c+b
  if 0<=x<8 and 0<=y<8:
   j=x*4+y//2;ST[i].append((j,a))
   u,v=r+2*a,c+2*b
   if 0<=u<8 and 0<=v<8:JP[i].append((j,u*4+v//2,a))
MB=[0]*32;KP=[0]*32;MI=[0]*32
for i in range(32):
 r=i//4;c=2*(i%4)+(r&1);n=3-min(3,abs(c*2-7)//2)
 MB[i]=r*8+n*3+6*(r==0)
 KP[i]=n*4+2*(2<=r<=5)
 MI[i]=(7-r)*4+3-i%4
def E(b,s):
 d=M=n=0
 for i,p in enumerate(b):
  if p:
   v=100 if p in(1,3)else 280
   t=MB[i]if p==1 else MB[MI[i]]if p==3 else KP[i]
   q=v+t
   if p<3:d+=q;M+=v
   else:d-=q;M-=v
   n+=1;f=1 if p<3 else-1
   for j,dr in ST[i]:
    if not b[j] and(p in(2,4)or dr==f):d+=2*f
 k=min(200,100+(24-n)*5)
 v=d*k//100
 if n<5 and abs(M)<100:v//=2
 return-v if s else v
def D(b,s,q,ph,tk,o):
 p=b[q];mn=p in(1,3);fw=1 if s==0 else-1;aj=0
 for m,l,dr in JP[q]:
  x=b[m]
  if x and(x-1)//2!=s and not b[l] and(not mn or dr==fw):
   aj=1;b[l],b[q],b[m]=p,0,0
   if mn and l//4==7*(s==0):o.append((ph+(l,),tk+(m,)))
   else:D(b,s,l,ph+(l,),tk+(m,),o)
   b[q],b[l],b[m]=p,0,x
 if not aj and tk:o.append((ph,tk))
def F(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and(p-1)//2==s:D(b,s,i,(i,),(),c)
 return c
def G(b,s):
 c=F(b,s)
 if c:return c
 q=[];fw=1 if s==0 else-1
 for i,p in enumerate(b):
  if p and(p-1)//2==s:
   mn=p in(1,3)
   for l,dr in ST[i]:
    if not b[l] and(not mn or dr==fw):q.append(((i,l),()))
 return q
def A(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for t in m[1]:c[t]=0
 l=m[0][-1]
 if p in(1,3)and l//4==7*(p==1):p+=1
 c[l]=p;return c
TT={};KI=[[None,None]for _ in range(64)];ND=0;BD=12000
class X(Exception):pass
def O(b,ms,tm,pl):
 def k(m):
  v=sum(300 if b[t] in(2,4)else 100 for t in m[1])*10;l=m[0][-1];p=b[m[0][0]]
  if p in(1,3)and l//4==7*(p==1):v+=500
  if m==tm:v+=10000
  if pl<64 and(m==KI[pl][0]or m==KI[pl][1]):v+=800
  return v
 return sorted(ms,key=k,reverse=True)
def S(b,s,d,a,be,pl):
 global ND;ND+=1
 if ND>BD:raise X
 if pl>64:return E(b,s)
 if d<=0:
  c=F(b,s)
  if not c:return E(b,s)
  ms=O(b,c,None,pl)
 else:
  k=(bytes(b),s);e=TT.get(k)
  if e and e[0]>=d:
   if e[1]==0:return e[2]
   if e[1]==1 and e[2]>=be:return e[2]
   if e[1]==2 and e[2]<=a:return e[2]
  ms=G(b,s)
  if not ms:return-10000+pl
  ms=O(b,ms,e[3]if e else None,pl)
 bt=-100000;bm=None;fl=2
 for m in ms:
  v=-S(A(b,m),1-s,d-1,-be,-a,pl+1)
  if v>bt:bt=v;bm=m
  if bt>a:a=bt;fl=0
  if a>=be:
   fl=1
   if d>0 and not m[1] and pl<64:KI[pl][1]=KI[pl][0];KI[pl][0]=m
   break
 if d>0:
  if len(TT)>99999:TT.clear()
  TT[k]=(d,fl,bt,bm)
 return bt
def R(b,s,lg):
 ms=G(b,s);sm={''.join(NM[i]for i in m[0]):m for m in ms}
 cd=[x for x in lg if x in sm]
 if not cd:return max(lg,key=len),-9999,0
 if len(cd)==1:return cd[0],0,0
 mv=[sm[x]for x in cd];bt=mv[0];bv=-100000;dp=0
 global ND;ND=0
 for d in range(1,15):
  try:
   mv=O(b,mv,bt,0);cu=None;cv=-100000;a=-100000
   for m in mv:
    v=-S(A(b,m),1-s,d-1,-100000,-a,1)
    if v>cv:cv=v;cu=m
    if v>a:a=v
   bt=cu;bv=cv;dp=d
  except X:break
 return''.join(NM[i]for i in bt[0]),bv,dp
def main():
 u=os.getenv('MAKEFUN_ENV_URL','http://127.0.0.1:8080').split('://',1)[-1]
 h,po=u.split(':');cn=C(h,int(po))
 def P(pa,o):
  nonlocal cn
  for _ in range(2):
   try:
    cn.request('POST',pa,json.dumps(o))
    r=cn.getresponse();t=r.read()
    if r.status>=400:return r.status,None
    return r.status,json.loads(t)
   except Exception:cn=C(h,int(po))
  return 0,None
 while 1:
  _,g=P('/game',{})
  if not g or g.get('status')=='done':return
  while g.get('status')=='your_move':
   ps=g['position'].split();b=['.bBwW'.index(ch)for ch in ps[0]];s=ps[1]=='w'
   mv,vl,dp=R(b,s,g['legal_moves'])
   if vl<=-1200 and dp>=4:
    _,g=P('/resign',{'game':g['game']});break
   _,g2=P('/move',{'game':g['game'],'move':mv})
   if g2 is None:
    _,g2=P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
    if g2 is None:return
   g=g2
main()
