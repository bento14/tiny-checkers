# checkers: bitboard alpha-beta, 4KB
import json,os,urllib.request as u
M=100000
S=[];J=[];P=[];E=[];D=((0,1),(2,3),(0,1,2,3))
def I(x,y):return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else -1
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);a=[];b=[];v=(0,0,2,4,7,11,16,0)[r]
 v+=3*(2<=r<=5 and 2<=f<=5);v-=f in(0,7);v+=(0,0,8,0,4,0,8,0)[f]*(r==0)
 P.append(v);E.append(3*(min(f,7-f)+min(r,7-r))-6)
 for d,g in((1,-1),(1,1),(-1,-1),(-1,1)):a.append(I(r+d,f+g));b.append(I(r+2*d,f+2*g))
 S.append(a);J.append(b)
C=(15<<28,15)
T={};L=[0]*256;Q=[0]*256;H=[0]*2048;N=0;G=0
class Z(Exception):pass
def V(B,W,K,s):
 m=p=n=0
 for b,f in((B,1),(W,-1)):
  while b:
   l=b&-b;q=l.bit_length()-1;b^=l;n+=1;t=q if f>0 else 31-q
   if K>>q&1:m+=300*f;p+=f*E[t]
   else:m+=100*f;p+=f*P[t]
 v=m+p+m*(24-n)//96
 return v if s==0 else -v
def j(a,q,k,o,t,n,m,c,s):
 y=0
 for x in D[2 if k else s]:
  l=J[q][x]
  if l<0 or o>>l&1:continue
  z=S[q][x]
  if not t>>z&1:continue
  y=1;w=n|1<<z
  if not k and C[s]>>l&1:m.append(a|l<<5|1024);c.append(w)
  else:j(a,l,k,o&~(1<<z),t&~(1<<z),w,m,c,s)
 if not y and n:m.append(a|q<<5);c.append(n)
def g(B,W,K,s):
 v,t=(B,W)if s==0 else(W,B);o=B|W;m=[];c=[];u=v
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;j(q,q,K>>q&1,o^l,t,0,m,c,s)
 if m:return m,c,1
 u=v
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;k=K>>q&1
  for x in D[2 if k else s]:
   z=S[q][x]
   if z>=0 and not o>>z&1:m.append(q|z<<5|1024*(not k and C[s]>>z&1));c.append(0)
 return m,c,0
def d(B,W,K,s,m,c):
 f=m&31;t=m>>5&31
 if s:B,W=B&~c,W^1<<f|1<<t
 else:B,W=B^1<<f|1<<t,W&~c
 K&=~c
 if K>>f&1:K^=1<<f|1<<t
 elif m>>10&1:K|=1<<t
 return B,W,K
def r(B,W,K,s,D,a,b,p,q,y):
 global N
 N+=1
 if G and N>G:raise Z
 if q>=40 or y>=400:return 0
 v,w,h=g(B,W,K,s)
 if not v:return -M+p
 if D<=0 and not h:return V(B,W,K,s)
 if D<0:D=0
 k=(B,W,K,s,q);z=T.get(k);A2=-1;B2=0
 if z:
  A2,B2=z[3],z[4]
  if z[0]>=D:
   t=z[1]
   if t>M-200:t-=p
   elif t<-M+200:t+=p
   if z[2]<2 or z[2]==2 and t>=b or z[2]==3 and t<=a:return t
 O=[]
 for m,c in zip(v,w):
  h=(m&31)*32+(m>>5&31)
  if m==A2 and c==B2:t=1<<28
  elif c:t=(1<<26)+c.bit_count()*16+(K&c).bit_count()*8+(m>>10&1)
  elif m>>10&1:t=1<<24
  elif m==L[p*2] and c==Q[p*2]:t=1<<22
  elif m==L[p*2+1] and c==Q[p*2+1]:t=(1<<22)-1
  else:t=H[s*1024+h]
  O.append((-t,m,c,h))
 O.sort();a0=a;e=-M-1;F=O[0][1];E=O[0][2]
 for _,m,c,h in O:
  B2,W2,K2=d(B,W,K,s,m,c)
  t=-r(B2,W2,K2,s^1,D-1,-b,-a,p+1,0 if c else q+1,y+1)
  if t>e:e=t;F=m;E=c
  if t>a:a=t
  if a>=b:
   if not c and not m>>10&1:
    if L[p*2]!=m or Q[p*2]!=c:L[p*2+1]=L[p*2];Q[p*2+1]=Q[p*2];L[p*2]=m;Q[p*2]=c
    H[s*1024+h]+=D*D+1
   break
 if len(T)>400000:T.clear()
 t=e
 if t>M-200:t+=p
 elif t<-M+200:t-=p
 T[k]=(D,t,3 if e<=a0 else 2 if e>=b else 1,F,E)
 return e
def A(B,W,K,s,q,y):
 global N,G
 v,w,_=g(B,W,K,s)
 if len(v)==1:return v[0],w[0]
 o=[(0,m,c)for m,c in zip(v,w)];X=o[0];n=(B|W).bit_count();U2=(8000,14000,10000)[(n<20)+(n<12)];N=0
 for D in range(1,65):
  G=0 if D==1 else U2;a=-M-1
  try:
   for i in range(len(o)):
    _,m,c=o[i];B2,W2,K2=d(B,W,K,s,m,c)
    t=-r(B2,W2,K2,s^1,D-1,-M-1,-a,1,0 if c else q+1,y+1)
    o[i]=(-t,m,c)
    if t>a:a=t
   o.sort(key=lambda x:x[0]);X=(o[0][1],o[0][2])
   if-o[0][0]>=M-128:break
   o=[(0,m,c)for _,m,c in o]
  except Z:break
 return X
def P2(p,b):
 try:return json.load(u.urlopen(os.environ["MAKEFUN_ENV_URL"]+p,json.dumps(b).encode()))
 except:exit(1)
def Y(t):
 s,side,q=t.split();B=W=K=0
 for i,ch in enumerate(s):
  z="bBwW".find(ch)
  if z+1:B|=(z<2)<<i;W|=(z>1)<<i;K|=(z&1)<<i
 return B,W,K,0 if side=="b" else 1,int(q)
def k(t):
 q=[(int(t[i+1])-1)*4+(ord(t[i])-97)//2 for i in range(0,len(t),2)];c=0
 for a,b in zip(q,q[1:]):
  x,v=a>>2,(a&3)*2+(a>>2&1);y,w=b>>2,(b&3)*2+(b>>2&1)
  if abs(y-x)==2:c|=1<<(x+y)*2+(v+w)//4
 return q[0],q[-1],c
def main():
 while(z:=P2("/game",{}))["status"]!="done":
  while z["status"]=="your_move":
   B,W,K,s,q=Y(z["position"]);m,c=A(B,W,K,s,q,z["plies"]);v=z["legal_moves"]
   t=next((x for x in v if k(x)==(m&31,m>>5&31,c)),v[0])
   z=P2("/move",{"game":z["game"],"move":t})
if __name__=="__main__":main()
