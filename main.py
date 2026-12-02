import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
ST=[[-1]*4 for _ in range(32)];JP=[[-1]*4 for _ in range(32)];DD=((1,-1),(1,1),(-1,-1),(-1,1))
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d,(dr,df) in enumerate(DD):
  a=r+dr;b=f+df
  if 0<=a<8 and 0<=b<8:ST[s][d]=a*4+(b>>1)
  a=r+2*dr;b=f+2*df
  if 0<=a<8 and 0<=b<8:JP[s][d]=a*4+(b>>1)
CB=15<<28;CW=15
PM=[ord(c)-40 for c in "'0,0(((')--*,//+.22/36627888((('"]
PK=[ord(c)-40 for c in '"(+%(.+%(.1+.41++14.+1.(%+.(%+("']
SN=["abcdefgh"[((s&3)*2+((s>>2)&1))]+str((s>>2)+1) for s in range(32)]
MATE=100000;BUD=6000;KV=[0];TT={};N=[0];LIM=[0];AB=[0];HI=[0]*2048
D=lambda k,s:(0,1,2,3) if k else ((0,1) if s==0 else (2,3))
def gen(b,w,k,sd):
 us=b if sd==0 else w;th=w if sd==0 else b;oc=b|w;cr=CB if sd==0 else CW;mv=[]
 def jp(s0,s,kg,ds,o,t,tk,ph):
  an=0
  for d in ds:
   l=JP[s][d]
   if l<0 or (o>>l)&1:continue
   m=ST[s][d]
   if not (t>>m)&1:continue
   an=1;z=tk|(1<<m);p=ph+(l,)
   if not kg and (cr>>l)&1:mv.append((s0|(l<<5)|(1<<10),z,p))
   else:jp(s0,l,kg,ds,o&~(1<<m),t&~(1<<m),z,p)
  if not an and tk:mv.append((s0|(s<<5),tk,ph))
 m=us
 while m:
  q=m&-m;s=q.bit_length()-1;m^=q
  jp(s,s,(k>>s)&1,D((k>>s)&1,sd),oc&~(1<<s),th,0,(s,))
 if mv:return mv
 m=us
 while m:
  q=m&-m;s=q.bit_length()-1;m^=q;kg=(k>>s)&1
  for d in D(kg,sd):
   t=ST[s][d]
   if t>=0 and not (oc>>t)&1:mv.append((s|(t<<5)|((1<<10) if not kg and (cr>>t)&1 else 0),0,(s,t)))
 return mv
def val(m,k,rv):
 s=0
 while m:
  q=m&-m;x=q.bit_length()-1;m^=q;y=x if rv==0 else 31-x
  if (k>>x)&1:s+=KV[0]+PK[y]
  else:s+=100+PM[y]
 return s
def ev(b,w,k,sd):
 n=(b|w).bit_count();KV[0]=130+(24-n)*4;mt=val(b,k,0)-val(w,k,1);sc=mt+mt*(24-n)//96
 return sc if sd==0 else -sc
def mk(b,w,k,sd,p,c):
 f=p&31;t=(p>>5)&31;o=(1<<f)|(1<<t)
 if sd==0:b^=o;w&=~c
 else:w^=o;b&=~c
 k&=~c
 if (k>>f)&1:k^=o
 elif (p>>10)&1:k|=1<<t
 return b,w,k
def sr(b,w,k,sd,d,a,be,pl,q):
 N[0]+=1
 if (LIM[0] and N[0]>LIM[0]) or AB[0]:AB[0]=1;return 0
 if q>=40:return 0
 mv=gen(b,w,k,sd)
 if not mv:return -MATE+pl
 if d<=0 and not mv[0][1]:return ev(b,w,k,sd)
 if d<0:d=0
 key=(b,w,k,sd,q);e=TT.get(key);tm=-1
 if e and e[0]>=d:
  s=e[1]
  if s>MATE-500:s-=pl
  elif s<-MATE+500:s+=pl
  if e[2]==0 or (e[2]==1 and s>=be) or (e[2]==2 and s<=a):return s
  tm=e[3]
 ol=[]
 for p,c,ph in mv:
  v=c.bit_count()*1000
  if p==tm:v+=1000000
  if (p>>10)&1:v+=500
  ol.append((-v-HI[sd*1024+(p&1023)],p,c))
 ol.sort();a0=a;best=-MATE-1;bp=bc=0
 for _,p,c in ol:
  nb,nw,nk=mk(b,w,k,sd,p,c)
  s=-sr(nb,nw,nk,1-sd,d-1,-be,-a,pl+1,0 if c else q+1)
  if AB[0]:return 0
  if s>best:best=s;bp=p;bc=c
  if s>a:a=s
  if a>=be:
   if not c and not (p>>10)&1:HI[sd*1024+(p&1023)]+=d*d+1
   break
 fl=2 if best<=a0 else 1 if best>=be else 0;st=best
 if st>MATE-500:st+=pl
 elif st<-MATE+500:st-=pl
 TT[key]=(d,st,fl,bp,bc)
 return best
def rt(b,w,k,sd,q):
 global HI
 mv=gen(b,w,k,sd)
 if len(mv)==1:return mv[0][2]
 HI=[0]*2048
 if len(TT)>9999:TT.clear()
 order=mv;best=mv[0][2];bs=-MATE
 for d in range(1,33):
  LIM[0]=0 if d==1 else BUD;N[0]=0;AB[0]=0;a=-MATE-1;sc=[]
  for p,c,ph in order:
   nb,nw,nk=mk(b,w,k,sd,p,c)
   s=-sr(nb,nw,nk,1-sd,d-1,-MATE-1,-a,1,0 if c else q+1)
   if AB[0]:break
   sc.append((s,p,c,ph))
   if s>a:a=s
  if AB[0]:break
  sc.sort(key=lambda x:x[0],reverse=True);order=[x[1:] for x in sc];best=order[0][2];bs=sc[0][0]
  if bs>=MATE-200:break
 return best
def post(p,body):
 req=u.Request(U+p,json.dumps(body).encode(),{"content-type":"application/json"})
 try:
  with u.urlopen(req) as r:return json.load(r)
 except:return None
def choose(g):
 s=g["position"].split();b=w=k=0
 for i,ch in enumerate(s[0]):
  if ch!='.':
   x=1<<i
   if ch in 'bB':b|=x
   else:w|=x
   if ch.isupper():k|=x
 p=rt(b,w,k,0 if s[1]=='b' else 1,int(s[2]));m="".join(SN[z] for z in p);L=g["legal_moves"]
 return m if m in L else L[0]
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g)}) or post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
