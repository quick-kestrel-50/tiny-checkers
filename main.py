import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL")
D=((1,-1),(1,1),(-1,-1),(-1,1))
def T(q,d,n):
 r=q>>2;f=(q&3)*2+(r&1);a,b=D[d];x=r+a*n;y=f+b*n
 return x*4+(y>>1) if 0<=x<8 and 0<=y<8 else -1
S=[T(q,d,1) for q in range(32) for d in range(4)]
J=[T(q,d,2) for q in range(32) for d in range(4)]
MP=[ord(c)-40 for c in "'0,0(((')--*,//+.22/36627888((('"]
MW=MP[::-1]
KP=[ord(c)-50 for c in ",25/285/28;58>;55;>85;82/582/52,"]
KW=KP[::-1]
CB=4026531840;CW=15;MT=100000
TT={};KI=[[0,0] for _ in range(256)];HI=[0]*2048;ND=[0];BG=20000
class X(Exception):pass
def K(b,w,k,s,q):return b|w<<32|k<<64|s<<96|q<<97
def Jm(st,sq,kg,a,b,oc,th,tk,cr,mv):
 n=0
 for d in range(a,b+1):
  ln=J[sq*4+d];md=S[sq*4+d]
  if ln<0 or oc>>ln&1 or not th>>md&1:continue
  n=1;t=tk|1<<md
  if not kg and cr>>ln&1:mv.append((st,ln,t))
  else:Jm(st,ln,kg,a,b,oc&~(1<<md),th&~(1<<md),t,cr,mv)
 if not n and tk:mv.append((st,sq,tk))
def gn(b,w,k,s):
 us=b if s==0 else w;th=w if s==0 else b;oc=b|w;mv=[];cr=CB if s==0 else CW;ps=[];m=us
 while m:
  x=m&-m;p=x.bit_length()-1;m^=x;kg=k>>p&1;a=0 if kg else 2*s;c=3 if kg else a+1;ps.append((p,kg,a,c));Jm(p,p,kg,a,c,oc&~(1<<p),th,0,cr,mv)
 if mv:return list(dict.fromkeys(mv))
 for p,kg,a,c in ps:
  for d in range(a,c+1):
   t=S[p*4+d]
   if t>=0 and not oc>>t&1:mv.append((p,t,0))
 return mv
def ev(b,w,k,s,q):
 mt=0;ps=0
 for m,sg,P,Q in((b,1,MP,KP),(w,-1,MW,KW)):
  while m:
   x=m&-m;p=x.bit_length()-1;m^=x
   if k>>p&1:mt+=sg*130;ps+=sg*Q[p]
   else:mt+=sg*100;ps+=sg*P[p]
 pc=(b|w).bit_count();sc=mt+ps+mt*(24-pc)//96
 if s:sc=-sc;mt=-mt
 if mt>0:sc-=q*q*mt//1600
 return sc
def sr(b,w,k,s,d,al,be,pl,q):
 ND[0]+=1
 if ND[0]>=BG:raise X
 if q>=40:return 0
 if pl>=128:return ev(b,w,k,s,q)
 mv=gn(b,w,k,s)
 if not mv:return -MT+pl
 if d<=0:
  cp=[m for m in mv if m[2]]
  if not cp:return ev(b,w,k,s,q)
  mv=cp
 ky=K(b,w,k,s,q);e=TT.get(ky);tm=0
 if e and e[0]>=d:
  tm=e[3]
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
 def ok(m):
  f,t,c=m;sc=HI[s*1024+f*32+t]//64
  if c:sc+=1000+100*c.bit_count()+30*(c&k).bit_count()-100-30*(k>>f&1)
  if f*32+t in KI[pl]:sc+=500
  if tm and m==tm:sc+=1000000
  return sc
 if len(mv)>1:mv.sort(key=ok,reverse=True)
 bs=-MT;bm=mv[0];a=al;cr=CB if s==0 else CW
 for i,m in enumerate(mv):
  f,t,c=m;p=f*32+t
  if s==0:nb=(b&~(1<<f))|1<<t;nw=w&~c
  else:nw=(w&~(1<<f))|1<<t;nb=b&~c
  nk=k&~(1<<f)&~c
  if k>>f&1 or cr>>t&1:nk|=1<<t
  nq=0 if c else q+1
  if i==0:sc=-sr(nb,nw,nk,1-s,d-1,-be,-a,pl+1,nq)
  else:
   r=1 if d>=3 and i>=3 and not c and p not in KI[pl] else 0
   sc=-sr(nb,nw,nk,1-s,d-1-r,-a-1,-a,pl+1,nq)
   if sc>a and sc<be:sc=-sr(nb,nw,nk,1-s,d-1,-be,-a,pl+1,nq)
  if sc>bs:bs=sc;bm=m
  if sc>=be:
   if not c:
    if KI[pl][0]!=p:KI[pl][1]=KI[pl][0];KI[pl][0]=p
    HI[s*1024+p]+=d*d
   TT[ky]=(d,1,bs,bm);return bs
  if sc>a:a=sc
 TT[ky]=(d,2 if bs<=al else 0,bs,bm);return bs
def rt(b,w,k,s,q):
 bs=None;ND[0]=0
 if len(TT)>1<<18:TT.clear()
 for d in range(1,40):
  try:
   sr(b,w,k,s,d,-MT,MT,0,q);e=TT.get(K(b,w,k,s,q))
   if e:bs=e[3]
   if e and abs(e[2])>=MT-200:break
  except X:break
 return bs
def ps(p,y):
 r=R.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(r) as z:return json.load(z)
 except E.HTTPError:sys.exit(p)
def mh(mv,legal):
 f,t,c=mv
 for ms in legal:
  a=[(int(ms[i+1])-1)*4+(ord(ms[i])-97)//2 for i in range(0,len(ms),2)]
  if a[0]!=f or a[-1]!=t:continue
  cp=0
  for x,y in zip(a,a[1:]):
   if abs(y-x)>6:cp|=1<<(x+y)//2
  if cp==c:return ms
 return legal[0]
def main():
 if not U:sys.exit()
 while True:
  g=ps("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   a,b_,c=g["position"].split();B=W=K=0
   for i,ch in enumerate(a):
    if ch!='.':
     v=1<<i;K|=v*(ch<'a');B|=v*(ch in 'bB');W|=v*(ch in 'wW')
   s=0 if b_=='b' else 1;mv=rt(B,W,K,s,int(c))
   ms=mh(mv,g["legal_moves"]) if mv else g["legal_moves"][0]
   g=ps("/move",{"game":g["game"],"move":ms})
if __name__=="__main__":main()
