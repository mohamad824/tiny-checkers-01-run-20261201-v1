import os,json,urllib.request as U
V=175;B=11000;I=10**6;MT=10**5;D=0xAA55AA55AA55AA55;FA=0x0101010101010101;FH=FA<<7
M={9:~FH,7:~FA,-7:~FH,-9:~FA}
X=[0]*64;Z=[0]*64
for q in range(64):r,f=q>>3,q&7;X[q]=100+r*r//2+f*(7-f)//3*2+(3,0,0,0,0,4,12,0)[r];Z[q]=V+(f*(7-f)+r*(7-r))//3
Y=[X[56-q//8*8+q%8]for q in range(64)]
class A(Exception):pass
T={};H=[0]*4096;N=0
def SH(x,d):x&=M[d];return x<<d if d>0 else x>>-d
def C(m,g,s):m|=g;return((9,m),(7,m),(-7,g),(-9,g))if s<1 else((-9,m),(-7,m),(9,g),(7,g))
def F(q,o,E,i,s,a,p,c,v,w2,O,k):
 x=0;u=1<<q;gn=1-2*s;P=(X,Y)[s]
 for d in(9,7,-7,-9)if i else((9,7)if s<1 else(-9,-7)):
  mb=SH(u,d)&o;lb=SH(mb,d)&E
  if lb:
   x=1;m=mb.bit_length()-1;l=lb.bit_length()-1;c2=c|mb;v2=v+(V if k&mb else 100);w3=w2+(Z if k&mb else(Y,X)[s])[m]
   if not i and l>>3==7-7*s:O.append((a,l,c2,1,p+(l,),v2,gn*(Z[l]-P[a]+w3),gn*(V-100+v2)))
   else:F(l,o&~mb,(E|mb|u)&~lb,i,s,a,p+(l,),c2,v2,w3,O,k)
 if not x and c:O.append((a,q,c,0,p,v,gn*((Z if i else P)[q]-(Z if i else P)[a]+w2),gn*v))
def G(b,w,k,s):
 o,p=(b,w)if s<1 else(w,b);E=D&~(b|w);m=o&~k;g=o&k;z=0;cf=C(m,g,s);P=(X,Y)[s];gn=1-2*s
 for d,v in cf:
  h=SH(SH(v,d)&p,d)&E
  if h:z|=SH(SH(h,-d)&p,-d)
 if z:
  O=[]
  while z:l=z&-z;q=l.bit_length()-1;z^=l;F(q,p,E,k>>q&1,s,q,(q,),0,0,0,O,k)
  return O
 O=[]
 for d,v in cf:
  L=SH(v,d)&E
  while L:
   l=L&-L;q=l.bit_length()-1;L^=l;a=q-d;i=k>>a&1;cr=i<1 and q>>3==7-7*s
   O.append((a,q,0,cr,(a,q),0,gn*((Z if i or cr else P)[q]-(Z if i else P)[a]),gn*(V-100)if cr else 0))
 return O
def MB(o,p,k,s,E):
 t=0
 for d,v in C(o&~k,o&k,s):h=SH(v,d);t+=(h&E).bit_count()+(SH(h&p,d)&E).bit_count()
 return t
def AP(b,w,k,s,e,t,m):
 a,q,c,cr,p,v,dv,dt=m;u=1<<a;z=1<<q;i=k>>a&1;b,w=(b^u|z,w&~c)if s<1 else(b&~c,w^u|z)
 k=k&~c&~u|z if i or cr else k&~c&~u
 return b,w,k,e+dv,t+dt
def O(mv,tm):
 mv.sort(key=lambda m:-(H[m[0]*64+m[1]]%3000+(100000+m[5]*10 if m[2]else 0)+(1000000 if m==tm else 0)));return mv
def S(b,w,k,s,n,d,a,be,p,e,t):
 global N;N+=1
 if N>B:raise A
 if n>39:return 0
 y=(b,w,k,s*64+(n>12 and n));hd,hf,hs,tm=T.get(y,(0,0,0,0))
 if d>0 and hd>=d and(hf<1 or(hs>=be if hf<2 else hs<=a)):return hs
 mv=G(b,w,k,s)
 if not mv:return-MT+p
 cp=mv[0][2]
 if d<1:
  if not cp:
   u=24-(b|w).bit_count();E=D&~(b|w);x=e+(MB(b,w,k,0,E)-MB(w,b,k,1,E))*(2+u//6)+t*u//90+4-8*s
   if n>12:x=x*(52-n)//40
   return x*(1-2*s)
  d=1
 if d>2 and not cp and t and e*(1-2*s)>=be:
  v=-S(b,w,k,1-s,n+1,d-3,-be,-be+1,p+1,e,t)
  if v>=be:return v
 x=-I;bm=0;a0=a
 for i,m in enumerate(O(mv,tm)):
  b2,w2,k2,e2,t2=AP(b,w,k,s,e,t,m);n2=0 if m[2]else n+1
  if i<1:v=-S(b2,w2,k2,1-s,n2,d-1,-be,-a,p+1,e2,t2)
  else:
   r=(2 if d>4 and i>6 else d>2 and i>2)and not cp and not m[3];v=-S(b2,w2,k2,1-s,n2,d-1-r,-a-1,-a,p+1,e2,t2)
   if v>a and(r or v<be):v=-S(b2,w2,k2,1-s,n2,d-1,-be,-a,p+1,e2,t2)
  if v>x:x,bm=v,m
  if v>a:a=v
  if a>=be:
   if not cp:H[m[0]*64+m[1]]+=d*d
   break
 T[y]=(d,0 if a0<x<be else 1 if x>=be else 2,x,bm);return x
def MS(m):return''.join('abcdefgh'[q&7]+str(q//8+1)for q in m[4])
def CH(pos,lg):
 global N
 if len(lg)<2:return lg[0]
 p=pos.split();s=p[1]>'b';n=int(p[2]);b=w=k=e=t=0
 for i,c in enumerate(p[0]):
  if c>'.':
   q=i*2+i//4%2;u=1<<q;g=c<'a';v=(Z if g else(X,Y)[c>'b'])[q]
   if c in'bB':b|=u;e+=v;t+=V if g else 100
   else:w|=u;e-=v;t-=V if g else 100
   if g:k|=u
 mv=[m for m in G(b,w,k,s)if MS(m)in lg]
 if not mv:return lg[0]
 if len(T)>5e5:T.clear()
 N=0;bm=mv[0];bs=0
 try:
  for d in range(1,64):
   a=-I;x=-I;z=0
   for m in O(mv,bm):
    b2,w2,k2,e2,t2=AP(b,w,k,s,e,t,m);v=-S(b2,w2,k2,1-s,0 if m[2]else n+1,d-1,-I,-a,1,e2,t2)
    if v>x:x,z=v,m
    if v>a:a=v
   bm,bs=z,x
   if abs(bs)>9000:break
 except A:pass
 return''if bs<=-750 and n<25 else MS(bm)
R=os.getenv('MAKEFUN_ENV_URL','')
def P(p,o):
 q=U.Request(R+p,data=json.dumps(o).encode());return json.loads(U.urlopen(q).read())
if R:
 r=P('/game',{})
 while r['status']!='done':
  if r['status']=='over':r=P('/game',{});continue
  m=CH(r['position'],r['legal_moves']);r=P('/resign',{'game':r['game']})if m==''else P('/move',{'game':r['game'],'move':m})
