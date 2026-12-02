import os,json,urllib.request as u
U=os.getenv('MAKEFUN_ENV_URL')
DR=[1,1,-1,-1];DF=[-1,1,-1,1]
def nb(s,d,k):
 r=s>>2;f=(s&3)*2+(r&1);a=r+DR[d]*k;b=f+DF[d]*k
 return a*4+(b>>1)if 0<=a<8 and 0<=b<8 else-1
ST=[nb(s,d,1)for s in range(32)for d in range(4)]
JP=[nb(s,d,2)for s in range(32)for d in range(4)]
PM=[1,6,3,6,2,2,2,0,2,7,7,4,7,10,10,5,9,14,14,11,16,19,19,14,20,22,22,22,0,0,0,-2]
PK=[-3,1,3,-1,1,5,3,-1,1,5,7,3,5,9,7,3,3,7,9,5,3,7,5,1,-1,3,5,1,-1,3,1,-3]
MA=10**5
N=[0];LM=[10**9];AB=[0];TT={}
def ev(b,w,k,sd):
 s=p=n=0
 for m,sg in((b,1),(w,-1)):
  while m:
   q=m&-m;m^=q;o=q.bit_length()-1;n+=1
   t=o if sg>0 else 31-o
   if k>>o&1:s+=sg*130;p+=sg*PK[t]
   else:s+=sg*100;p+=sg*PM[t]
 v=s+p+s*(24-n)//80
 return v if not sd else-v
def jm(s,kg,oc,th,tk,ou,d0,d1,fs,cr):
 an=0
 for d in range(d0,d1+1):
  l=JP[s*4+d]
  if l<0 or oc>>l&1:continue
  md=ST[s*4+d]
  if not th>>md&1:continue
  an=1;nt=tk|1<<md
  if not kg and cr>>l&1:ou.append((fs,l,nt,1))
  else:jm(l,kg,oc&~(1<<md),th&~(1<<md),nt,ou,d0,d1,fs,cr)
 if not an and tk:ou.append((fs,s,tk,0))
def gen(b,w,k,sd):
 us=w if sd else b;th=b if sd else w;oc=b|w
 d0=0 if sd==0 else 2;d1=d0+1;cr=15<<28 if sd==0 else 15
 ou=[];m=us
 while m:
  q=m&-m;m^=q;s=q.bit_length()-1;kg=k>>s&1
  a,b=(0,3)if kg else(d0,d1);jm(s,kg,oc&~(1<<s),th,0,ou,a,b,s,cr)
 if ou:return list(dict.fromkeys(ou)),1
 for s in range(32):
  if us>>s&1:
   kg=k>>s&1
   for d in range(0,4)if kg else range(d0,d1+1):
    t=ST[s*4+d]
    if t>=0 and not oc>>t&1:ou.append((s,t,0,1 if not kg and cr>>t&1 else 0))
 return ou,0
def ap(b,w,k,sd,mv):
 fs,to,tk,cr=mv;x=1<<fs|1<<to
 if sd==0:nb=b^x;nw=w&~tk
 else:nw=w^x;nb=b&~tk
 nk=k&~tk
 if k>>fs&1:nk^=x
 elif cr:nk|=1<<to
 return nb,nw,nk,sd^1
KI=[0]*64;HI=[0]*4096
def sr(b,w,k,sd,q,d,al,be,pl,gp):
 N[0]+=1
 if N[0]>=LM[0]:AB[0]=1;return 0
 if q>=40:return 0
 mv,cp=gen(b,w,k,sd)
 if not mv:return -MA+pl
 if gp>=400:return 0
 if d<=0 and not cp:return ev(b,w,k,sd)
 cl=400-gp
 key=(b,w,k,sd,q,cl);e=TT.get(key);tm=-1;tc=0
 if e:
  tm=e[3];tc=e[4]
  if e[0]>=d:
   s=e[1];s+=pl*(s<-MA+999)-pl*(s>MA-999)
   if e[2]==1 or e[2]==2 and s>=be or e[2]==3 and s<=al:return s
 sc=[]
 for mv0 in mv:
  fs,to,tk,cr=mv0;pk=fs|to<<5|cr<<10
  if pk==tm and tk==tc:v=1<<30
  elif tk:v=(1<<29)+(tk.bit_count()+(tk&k).bit_count())*8+cr
  elif cr:v=1<<28
  elif pk==KI[pl]:v=1<<27
  else:v=HI[sd*2048+pk]
  sc.append((-v,mv0))
 sc.sort()
 bs=-MA-1;bm=mv[0];a0=al
 for _,mv0 in sc:
  nb,nw,nk,ns=ap(b,w,k,sd,mv0)
  s=-sr(nb,nw,nk,ns,0 if mv0[2] else q+1,d-1,-be,-al,pl+1,gp+1)
  if AB[0]:return 0
  if s>bs:bs=s;bm=mv0
  if s>al:al=s
  if al>=be:
   if not mv0[2] and not mv0[3]:
    pk=mv0[0]|mv0[1]<<5|mv0[3]<<10
    KI[pl]=pk;HI[sd*2048+pk]+=d*d+1
   break
 fl=1+(bs>=be)+2*(bs<=a0)
 st=bs+pl*(bs>MA-999)-pl*(bs<-MA+999)
 TT[key]=(d,st,fl,bm[0]|bm[1]<<5|bm[3]<<10,bm[2])
 if len(TT)>3e5:TT.clear()
 return bs
def rt(b,w,k,sd,q,gp):
 mv,_=gen(b,w,k,sd)
 if len(mv)==1:return mv[0]
 N[0]=0;AB[0]=0
 od=list(mv)
 for d in range(14):
  LM[0]=10**9 if d==0 else 15000;AB[0]=0
  al=-MA-1;sc=[]
  for mv0 in od:
   nb,nw,nk,ns=ap(b,w,k,sd,mv0)
   s=-sr(nb,nw,nk,ns,0 if mv0[2] else q+1,d,-MA-1,1-al,1,gp+1)
   if AB[0]:break
   sc.append((-s,mv0))
   if s>al:al=s
  if AB[0]:break
  sc.sort()
  od=[m for _,m in sc];best=od[0]
  if sc[0][0]<=-MA+200:break
 return best
def pk(mv,lg):
 fs,to,tk,_=mv
 for s in lg:
  sq=[(ord(s[i+1])-49)*4+((ord(s[i])-97)>>1)for i in range(0,len(s),2)]
  if sq[0]!=fs or sq[-1]!=to:continue
  c=0
  for a,b in zip(sq,sq[1:]):c|=(1<<((a+b)//2+(a>>2&1)))*(abs(a-b)>5)
  if c==tk:return s
 return lg[0]
def rq(p,o):
 with u.urlopen(U+p,json.dumps(o).encode())as x:return json.load(x)
def mn():
 g=rq('/game',{})
 while g['status']!='done':
  if g['status']!='your_move':g=rq('/game',{});continue
  s,si,q=g['position'].split();b=w=k=0
  for i,ch in enumerate(s):
   if ch in'bB':b|=1<<i
   elif ch in'wW':w|=1<<i
   if ch.isupper():k|=1<<i
  mv=rt(b,w,k,si=='w',int(q),g['plies'])
  try:g=rq('/move',{'game':g['game'],'move':pk(mv,g['legal_moves'])})
  except Exception:g=rq('/game',{})
mn()
