import json,os,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:S[s].append((a*4+(b>>1),dr))
  a,b=r+2*dr,f+2*df
  if 0<=a<8 and 0<=b<8:J[s].append((a*4+(b>>1),(r+dr)*4+(f+df>>1),dr))
PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 PM[q]=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+((0,0,8,0,4,0,8,0)[f] if r==0 else 0)
 PK[q]=3*(min(f,7-f)+min(r,7-r))-6
def cr(p,la,d):return p&1 and(la>=28 if d==0 else la<4)
def gen(b,d):
 cp=[];mv=[]
 def rc(s,p,pa,ca):
  for la,mi,dr in J[s]:
   if b[la]or not b[mi]or(b[mi]<3)==(d==0):continue
   if p&1 and(dr>0)!=(d==0):continue
   q=b[mi];b[mi]=0;b[s]=0;b[la]=p
   if cr(p,la,d):cp.append((pa+(la,),ca+(mi,)))
   else:
    n=len(cp);rc(la,p,pa+(la,),ca+(mi,))
    if len(cp)==n:cp.append((pa+(la,),ca+(mi,)))
   b[mi]=q;b[s]=p;b[la]=0
 for s in range(32):
  p=b[s]
  if p and(p<3)==(d==0):
   rc(s,p,(s,),())
   for t,dr in S[s]:
    if not b[t] and(p&1==0 or(dr>0)==(d==0)):mv.append(((s,t),()))
 return cp or mv
def do(b,m,d):
 pa,ca=m;p=b[pa[0]];cv=tuple(b[x]for x in ca)
 for x in ca:b[x]=0
 b[pa[0]]=0;b[pa[-1]]=2+d*2 if cr(p,pa[-1],d)else p
 return p,cv
def un(b,m,z):
 pa,ca=m;p,cv=z
 b[pa[-1]]=0;b[pa[0]]=p
 for x,v in zip(ca,cv):b[x]=v
def ev(b):
 m=0;p=0;n=0
 for q,x in enumerate(b):
  if x==1:m+=100;p+=PM[q];n+=1
  elif x==2:m+=130;p+=PK[q];n+=1
  elif x==3:m-=100;p-=PM[q^28];n+=1
  elif x==4:m-=130;p-=PK[q^28];n+=1
 return m+p+m*(24-n)//96
N=0;TT={};KI=[[0,0]for _ in range(512)];HI=[0]*2048
class T(Exception):pass
def vv(b,m):return-sum(300 if b[x]%2==0 else 100 for x in m[1])
def qs(b,d,al,be,sp,nc,pt):
 global N;N+=1
 if N>LIM:raise T
 if nc>=40:return 0
 mv=gen(b,d)
 if not mv:return-100000+sp
 if pt>=400:return 0
 st=ev(b);st=st if d==0 else-st
 if st>=be:return be
 if st>al:al=st
 if not mv[0][1]:return al
 mv.sort(key=lambda m:vv(b,m))
 for m in mv:
  z=do(b,m,d);s=-qs(b,1-d,-be,-al,sp+1,0 if m[1]else nc+1,pt+1);un(b,m,z)
  if s>al:al=s
  if al>=be:return al
 return al
def ab(b,d,dep,al,be,sp,nc,pt):
 global N;N+=1
 if N>LIM:raise T
 if nc>=40:return 0
 mv=gen(b,d)
 if not mv:return-100000+sp
 if pt>=400:return 0
 if dep<=0:return qs(b,d,al,be,sp,nc,pt)
 oa=al;bm=None
 k=(tuple(b),d,nc);e=TT.get(k)
 if e and e[0]>=dep:
  if e[2]==0:return e[1]
  bm=e[3]
 def kf(m):
  if m==bm:return(0,0)
  if m[1]:return(1,-len(m[1])*999+vv(b,m))
  if m in KI[sp]:return(2,0)
  return(3,-HI[d*1024+m[0][0]*32+m[0][-1]])
 mv.sort(key=kf)
 for m in mv:
  z=do(b,m,d);nc2=0 if m[1]else nc+1
  r=1 if dep>=3 and m!=mv[0] and not m[1] and m not in KI[sp]else 0
  s=-ab(b,1-d,dep-1-r,-be,-al,sp+1,nc2,pt+1)
  if r and s>al:s=-ab(b,1-d,dep-1,-be,-al,sp+1,nc2,pt+1)
  un(b,m,z)
  if s>al:al=s;bm=m
  if al>=be:break
 if al>=be and not m[1]:
  KI[sp][1]=KI[sp][0];KI[sp][0]=m
  HI[d*1024+m[0][0]*32+m[0][-1]]+=dep*dep
 TT[k]=(dep,al,0 if bm and al>oa and al<be else 1,bm)
 if len(TT)>300000:TT.clear()
 return al
def sr(b,d,nc,pt):
 mv=gen(b,d)
 if len(mv)<2:return mv[0]if mv else((0,0),())
 global N,LIM
 N=0;LIM=20000;best=mv[0]
 for dep in range(2,40):
  try:
   al=-10**6;bm=None;sc={}
   for m in mv:
    z=do(b,m,d);s=-ab(b,1-d,dep-1,-10**6,10**6,1,0 if m[1]else nc+1,pt+1);un(b,m,z)
    sc[m]=s
    if s>al:al=s;bm=m
   best=bm;mv.sort(key=lambda m:-sc[m])
  except T:break
 return best
def post(p,bo):
 r=u.Request(E+p,json.dumps(bo).encode(),{'content-type':'application/json'})
 with u.urlopen(r) as x:return json.load(x)
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   a=g['position'].split()
   b=['.bBwW'.index(c)for c in a[0]];d=0 if a[1]=='b' else 1
   m=sr(b,d,int(a[2]),g['plies'])
   nm=''.join(F[(s&3)*2+(s>>2&1)]+str((s>>2)+1)for s in m[0])
   if nm not in g['legal_moves']:nm=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':nm})
if __name__=='__main__':main()
