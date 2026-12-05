import json as j,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=u.Request(U+p,data=j.dumps(b).encode())
 try:
  with u.urlopen(r)as x:return j.load(x)
 except Exception:raise
R=(6,3,6,9,12,15,28,21);C=(0,0,3,3,3,3,0,0)
PM=tuple(R[q>>3]+C[q&7]for q in range(64))
PK=tuple(4 if 1<q&7<6 and 1<q>>3<6 else 0 for q in range(64))
M64=(1<<64)-1;FA=M64//255;FH=FA<<7;F01=FA|FA<<1;F67=FA<<6|FH
TT={};N=0;BUD=6000
class X(Exception):pass
def md(c,k,s,l):
 if k:return(PK[l]-PK[s])*(1-2*c)
 if c==0:return(200+PK[l]-PM[s])if l>55 else PM[l]-PM[s]
 return(-200-PK[l]+PM[63-s])if l<8 else PM[63-s]-PM[63-l]
def up(a,b,s,l,c,k):
 if k or(l>55 if c==0 else l<8):return a&~(1<<s),b&~(1<<s)|1<<l
 return a&~(1<<s)|1<<l,b
def hc(B,c):
 bm,bk,wm,wk=B;O=bm|bk|wm|wk;E0=M64^O
 if c:E=bm|bk;M=wm;K=wk
 else:E=wm|wk;M=bm;K=bk
 a=(E>>7)&(E0>>14);b=(E>>9)&(E0>>18);d=(E<<7)&(E0<<14);e=(E<<9)&(E0<<18)
 return(((M|K)&d&~F67)|((M|K)&e&~F01)|(K&a&~F01)|(K&b&~F67))if c else(((M|K)&a&~F01)|((M|K)&b&~F67)|(K&d&~F67)|(K&e&~F01))
def jp(M,K,em,ek,c,s,k,pa,dv,R):
 E=em|ek;O=M|K|E;f=0
 for d in((7,9,-7,-9)if k else(7,9)if c==0 else(-7,-9)):
  o=s+d;l=s+2*d
  if 0<=l<64 and abs((l&7)-(s&7))==2 and E>>o&1 and not O>>l&1:
   f=1;a,b,cc,dd=M,K,em,ek
   a,b=up(a,b,s,l,c,k)
   cc&=~(1<<o);dd&=~(1<<o)
   v=(100+PM[o if c else 63-o])if em>>o&1 else 300+PK[o]
   if c:v=-v
   d2=dv+v
   if not k and(l>55 if c==0 else l<8):R.append((1000+100*len(pa),d2+md(c,k,pa[0],l),(a,b,cc,dd)if c==0 else(cc,dd,a,b),pa+(l,)))
   else:jp(a,b,cc,dd,c,l,k,pa+(l,),d2,R)
 if not f and len(pa)>1:R.append((1000+100*(len(pa)-1),dv+md(c,k,pa[0],pa[-1]),(M,K,em,ek)if c==0 else(em,ek,M,K),pa))
def st(M,K,em,ek,c,O,R):
 P=M|K
 while P:
  s=(P&-P).bit_length()-1;P&=P-1;k=K>>s&1
  for d in((7,9,-7,-9)if k else(7,9)if c==0 else(-7,-9)):
   o=s+d
   if 0<=o<64 and abs((o&7)-(s&7))==1 and not O>>o&1:
    a,b,cc,dd=M,K,em,ek
    a,b=up(a,b,s,o,c,k)
    R.append((0,md(c,k,s,o),(a,b,cc,dd)if c==0 else(cc,dd,a,b),(s,o)))
def gen(B,c,co=0):
 bm,bk,wm,wk=B
 M,K,em,ek=(wm,wk,bm,bk)if c else(bm,bk,wm,wk)
 R=[]
 if hc(B,c):
  P=M|K
  while P:
   s=(P&-P).bit_length()-1;P&=P-1;jp(M,K,em,ek,c,s,K>>s&1,(s,),0,R)
  return R
 if co:return[]
 st(M,K,em,ek,c,bm|bk|wm|wk,R)
 return R
def sr(B,c,d,a,b,pl,q,e):
 global N;N+=1
 if N>BUD:raise X
 k=B+(c,);t=TT.get(k);mv=None
 if t:
  mv=t[3]
  if t[0]>=d:
   v=t[1]
   if t[2]==0:return v
   if t[2]==1:a=max(a,v)
   else:b=min(b,v)
   if a>=b:return v
 if d<=0:
  v=e if c==0 else -e
  if q>14:return v
  cs=gen(B,c,1)
  if not cs:return(-9999+pl)if not gen(B,c)else v
  a=max(a,v);cs.sort(reverse=True)
  for sc,de,B2,pa in cs:
   s=-sr(B2,1-c,0,-b,-a,pl+1,q+1,e+de)
   if s>a:a=s
   if a>=b:break
  return a
 ms=gen(B,c)
 if not ms:return-9999+pl
 ao=a;bv=-99999;bt=None
 ms.sort(reverse=True)
 if mv:ms.sort(key=lambda m:m[3]!=mv)
 for i,(sc,de,B2,pa)in enumerate(ms):
  lm=i>1 and d>=3
  s=-sr(B2,1-c,d-2,-a-1,-a,pl+1,0,e+de)if lm else-sr(B2,1-c,d-1,-b,-a,pl+1,0,e+de)
  if lm and s>a:s=-sr(B2,1-c,d-1,-b,-a,pl+1,0,e+de)
  if s>bv:bv=s;bt=pa
  if s>a:a=s
  if a>=b:break
 TT[k]=(d,bv,2 if bv<=ao else 1 if bv>=b else 0,bt)
 return bv
def tx(pa):return"".join("abcdefgh"[q&7]+str((q>>3)+1)for q in pa)
def rt(B,c,e0):
 global N,BUD
 ms=gen(B,c)
 if len(ms)==1:return tx(ms[0][3])
 n=(B[0]|B[1]|B[2]|B[3]).bit_count()
 BUD=(6000,10000,16000)[(n<20)+(n<12)]
 N=0;best=ms[0][3]
 ms.sort(reverse=True)
 for d in range(1,13):
  try:
   bv=-99999;bb=best
   for sc,de,B2,pa in ms:
    s=-sr(B2,1-c,d-1,-99999,99999,1,0,e0+de)
    if s>bv:bv=s;bb=pa
   best=bb
   if bv>9000:break
  except X:break
 return tx(best)
def bd(p):
 B=[0]*4;e=0
 for i,ch in enumerate(p.split()[0]):
  if ch!='.':
   q=(i//4)*8+(i%4)*2+(i//4)%2;j="bBwW".index(ch);B[j]|=1<<q
   e+=(100+PM[q],300+PK[q],-100-PM[63-q],-300-PK[q])[j]
 return tuple(B),e
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  c=0 if g["colour"][0]=="b"else 1
  B,e0=bd(g["position"])
  mo=rt(B,c,e0)
  if mo not in(lm:=g["legal_moves"]):mo=lm[0]
  g=P("/move",{"game":g["game"],"move":mo})
