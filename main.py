import json,os,http.client as h
U=os.environ['MAKEFUN_ENV_URL']
u=U[7:].split(':')
c=h.HTTPConnection(u[0],int(u[1]))
Z=-100000
S=[[-1]*4 for _ in range(32)];P=[r[:] for r in S]
M=[0]*32;X=[0]*32;D=((0,1),(2,3),(0,1,2,3));F=(-3,0,0,5,5,0,0,-3)
for q in range(32):
 r=q>>2;f=(q&3)*2+(q>>2&1)
 M[q]=r*7+F[f]+6*(r==0)
 X[q]=6-abs(f-3.5)-abs(r-3.5)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+y//2
for q in range(32):P[q]=[S[S[q][d]][d] if S[q][d]>=0 else -1 for d in range(4)]
def J(q,o,t,a,p,k,d,w,z):
 y=0
 for i in d:
  l=P[q][i]
  if l<0 or o>>l&1:continue
  m=S[q][i]
  if not t>>m&1:continue
  y=1;n=o&~(1<<m)&~(1<<q)|1<<l
  if not k and w>>l&1:z.append((p+(l,),a|1<<m,1))
  else:J(l,n,t&~(1<<m),a|1<<m,p+(l,),k,d,w,z)
 if not y and a:z.append((p,a,0))
def G(B,W,K,s):
 u,t=(B,W) if s==0 else (W,B);o=B|W;w=0xF0000000 if s==0 else 15;z=[]
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  k=K>>q&1
  J(q,o,t,0,(q,),k,D[2 if k else s],w,z)
 if z:return[(p[0],p[-1],a,r,p) for p,a,r in z]
 z=[];m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  k=K>>q&1;d=D[2 if k else s]
  for i in d:
   v=S[q][i]
   if v>=0 and not o>>v&1:z.append((q,v,0,not k and w>>v&1,(q,v)))
 return z
def V(B,W,K,s,v):
 f,t,a,r,p=v;u,e=(B,W) if s==0 else (W,B)
 u=u&~(1<<f)|1<<t;e&=~a;N=K&~(1<<f)&~a
 if r or K>>f&1:N|=1<<t
 return(u,e,N)if s==0 else(e,u,N)
def E(B,W,K,s):
 a=b=0;m=B
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if K>>q&1:a+=200;b+=X[q]
  else:a+=100;b+=M[q]
 m=W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  j=31-q
  if K>>q&1:a-=200;b-=X[j]
  else:a-=100;b-=M[j]
 n=bin(B|W).count('1');v=a+b+int(a*(24-n)/96)
 return v if s==0 else -v
N=[0];L=9;T={};I=[0]*128;H=[0]*2048
A=Exception
def R(B,W,K,s,y,d,a,b,p):
 N[0]+=1
 if N[0]>L:raise A
 if y>39:return 0
 h=B|W<<32|K<<64|s<<96;e=T.get(h)
 if e and e[0]>=d:
  _,g,c,_=e
  if g==1:return c
  if g==2 and c>=b:return c
  if g==3 and c<=a:return c
 v=G(B,W,K,s)
 if not v:return Z+p
 if d<=0 and not v[0][2]:return E(B,W,K,s)
 t=e[3]if e else 0;w=(I[p*2],I[p*2+1])if p<64 else(0,0);z=s<<10;o=[]
 for x in v:
  k=x[0]|x[1]<<5;u=0
  if k==t:u=1<<28
  elif x[2]:u=10000+100*bin(x[2]).count('1')+100*bin(x[2]&K).count('1')
  else:
   if k in w:u=5000
   else:u=H[z+x[0]*32+x[1]]>>4
  if x[3]:u+=800
  o.append((-u,x))
 o.sort();v=[x for _,x in o]
 f=Z;g=0;c=a
 for x in v:
  B2,W2,K2=V(B,W,K,s,x);q2=0 if x[2] else y+1
  r=-R(B2,W2,K2,1-s,q2,d-1,-b,-c,p+1)
  if r>f:f=r;g=x[0]|x[1]<<5
  if r>c:c=r
  if c>=b:
   if not x[2] and p<64:
    k=x[0]|x[1]<<5
    if k!=I[p*2]:I[p*2+1]=I[p*2];I[p*2]=k
    H[z+x[0]*32+x[1]]+=d*d
   break
 T[h]=(d,3 if f<=a else 2 if f>=b else 1,f,g)
 return f
def O(B,W,K,s,y,n=None):
 global T,I,H,L
 T={};I=[0]*128;H=[0]*2048
 v=G(B,W,K,s)
 if len(v)==1:return v[0],0
 N[0]=0;L=8000+(24-bin(B|W).count('1'))*1000
 r=[(0,x) for x in v];B0=v[0];S0=Z
 try:
  for d in range(1,40):
   r.sort(reverse=True);a=Z;b=-Z;w=[];j=Z
   for _,x in r:
    B2,W2,K2=V(B,W,K,s,x);q2=0 if x[2] else y+1
    c=-R(B2,W2,K2,1-s,q2,d-1,-b,-a,1);w.append((c,x))
    if c>j:j=c;B0=x
    if c>a:a=c
   r=w;S0=j
 except A:pass
 if n and S0>40:
  for c,x in sorted(r,reverse=True):
   if S0-c>20:continue
   B2,W2,K2=V(B,W,K,s,x);k=B2|W2<<32|K2<<64|(1-s)<<96
   if n.get(k,0)==0:B0=x;break
 return B0,S0
def Y(p,b):
 try:
  c.request('POST',p,body=json.dumps(b))
  return json.loads(c.getresponse().read())
 except Exception:return {}
while 1:
 g=Y('/game',{})
 if not g.get('status'):g=Y('/game',{})
 if not g.get('status'):break
 if g['status']=='done':break
 n={}
 while g.get('status')=='your_move':
  z=g['position'].split();B=W=K=0
  for i,ch in enumerate(z[0]):
   if ch!='.':
    if ch in'bB':B|=1<<i
    else:W|=1<<i
    if ch.isupper():K|=1<<i
  s=0 if z[1]=='b' else 1;y=int(z[2]);k=B|W<<32|K<<64|s<<96
  n[k]=n.get(k,0)+1
  m,_=O(B,W,K,s,y,n);l=g['legal_moves']
  t=''.join('abcdefgh'[(q&3)*2+(q>>2&1)]+str((q>>2)+1) for q in m[4])
  if t not in l:t=l[0]
  g=Y('/move',{'game':g['game'],'move':t})
  if not g.get('status'):g=Y('/move',{'game':g['game'],'move':l[0]})
