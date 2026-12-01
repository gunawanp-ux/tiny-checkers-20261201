import os,json,urllib.request as u
J=[];S=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);j=[];t=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   t.append(x*4+y//2);x+=a;y+=b
   if 0<=x<8 and 0<=y<8:j.append(((r+a)*4+(f+b)//2,x*4+y//2))
 J.append(j);S.append(t)
def gen(b,s):
 C=[]
 def jp(i,p,pa,ca):
  a=0
  for m,l in J[i]:
   v=b[m]
   if v*s<0 and not b[l]:
    b[i]=0;b[m]=0
    c=abs(p)==1 and (l>>2)==(7 if s>0 else 0)
    b[l]=2*s if c else p
    if c:C.append((pa+(l,),ca+(m,)))
    else:jp(l,p,pa+(l,),ca+(m,))
    a=1;b[l]=0;b[m]=v;b[i]=p
  if not a and ca:C.append((pa,ca))
 for i,p in enumerate(b):
  if p*s>0:jp(i,p,(i,),())
 if C:return sorted(C,key=lambda m:-len(m[1]))
 Q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for l in S[i]:
    if not b[l] and (abs(p)==2 or (l>>2)-(i>>2)==s):Q.append(((i,l),()))
 return Q
def mk(b,pa,ca):
 p=b[pa[0]];b[pa[0]]=0;v=[]
 for c in ca:v.append(b[c]);b[c]=0
 e=pa[-1]
 b[e]=2*(1 if p>0 else -1) if abs(p)==1 and (e>>2)==(7 if p>0 else 0) else p
 return p,v
def un(b,pa,ca,p,v):
 b[pa[-1]]=0
 for c,x in zip(ca,v):b[c]=x
 b[pa[0]]=p
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i>>2;v=100 if abs(p)==1 else 300
   if abs(p)==1:
    v+=6*(r if p>0 else 7-r)
    if i in(0,3,28,31):v+=8
   else:
    f=(i&3)*2+(r&1);v+=3*(3-max(abs(f-3.5),abs(r-3.5)))
   t+=v if p>0 else -v
 return t*s
N=[0];LIM=9000;TT={}
class A(Exception):pass
def sr(b,s,d,a,be,pl,q):
 N[0]+=1
 if N[0]>LIM:raise A
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(b,s)
 if not ms:return -99990+pl
 if e and e[3] and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 if d<=0:
  v=ev(b,s)
  if v>=be:return v
  if v>a:a=v
  if not ms[0][1] or q>10:return a
 f=2;bm=None
 for pa,ca in ms:
  p,v=mk(b,pa,ca)
  x=-sr(b,-s,d-1,-be,-a,pl+1,q+1)
  un(b,pa,ca,p,v)
  if x>=be:
   TT[k]=(d,be,1,None);return be
  if x>a:a=x;f=0;bm=(pa,ca)
 TT[k]=(d,a,f,bm);return a
def rt(b,s,ms):
 bs=None;bo=ms
 for d in range(1,13):
  N[0]=0
  try:
   sc=[]
   for pa,ca,st in bo:
    p,v=mk(b,pa,ca)
    x=-sr(b,-s,d-1,-10**9,10**9,1,0)
    un(b,pa,ca,p,v)
    sc.append((x,st,pa,ca))
   sc.sort(key=lambda z:-z[0])
   bs=sc[0][1];bo=[(x[2],x[3],x[1]) for x in sc]
  except A:break
 return bs or ms[0][2]
def sq(n):
 return (int(n[1])-1)*4+(ord(n[0])-97)//2
def nm(i):
 r=i>>2;f=(i&3)*2+(r&1);return chr(97+f)+str(r+1)
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def call(p,d):
 q=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.loads(u.urlopen(q,timeout=9).read())
def choose(g):
 p=g['position'].split();b=[0]*32
 for i,c in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
 s=1 if p[1]=='b' else -1
 lm=g['legal_moves']
 if len(lm)==1:return lm[0]
 ms=[]
 for st in lm:
  pa=tuple(sq(st[i:i+2]) for i in range(0,len(st),2));ca=[]
  for x,y in zip(pa,pa[1:]):
   if abs((x>>2)-(y>>2))==2:
    rx=(x>>2)+(y>>2);fx=(x&3)*2+((x>>2)&1)+(y&3)*2+((y>>2)&1)
    ca.append((rx//2)*4+(fx//2)//2)
  ms.append((pa,tuple(ca),st))
 return rt(b,s,ms)
while 1:
 g=call('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  g=call('/move',{'game':g['game'],'move':choose(g)})
