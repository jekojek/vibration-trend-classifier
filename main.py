import json,math,os
from statistics import median as M
def p(v):
 o=[]
 for i in range(len(v)):
  s=sorted(v[max(0,i-2):i+3]);n=len(s);a=.75*(n-1);j=int(a);f=a-j
  o.append(s[j] if j+1>=n else s[j]+(s[j+1]-s[j])*f)
 return o
def q(v):return[M(v[max(0,i-1):i+2])for i in range(len(v))]
def S(a,b,c,d,e,f):
 m=len(a);i=max(range(m),key=lambda x:b[x]);h=b[i]
 if h<=e+.2:return None
 if a[i]>=a[0]+.8*(a[-1]-a[0]):return None
 if abs(f-e)>.25:return None
 g=max(e,f)+.1;r=max(e,f)+.05;j=max(range(m),key=lambda x:c[x]);s=j
 while s>0 and c[s-1]>g:s-=1
 k=j
 while k+1<m and c[k+1]>g:k+=1
 if k-s+1<3 or a[k]-a[s]<1:return None
 w=[x for x in range(s,k+1)if b[x]>r]
 if len(w)<3 or a[w[-1]]-a[w[0]]<1:return None
 if m-1-k<5:return None
 if M(b[-5:])>f+.15 and abs(M(b[-5:])-h)<=.2:return None
 y=s
 while y>0 and d[y-1]>e+.05:y-=1
 return (a[y-1]+a[y])/2 if y>0 else a[0]
def D(a,c):
 m=len(a);P=[0]
 for x in c:P.append(P[-1]+x)
 b=None;u=0
 for k in range(1,m):
  if k<6 or m-k<7 or a[k-1]-a[0]<10 or a[-1]-a[k]<14:continue
  d=(P[m]-P[k])/(m-k)-P[k]/k
  if d>u:u,b=d,k
 if b is None:return None
 k=b;v=M(c[k:])-M(c[:k]);A=c[max(0,k-8):k];B=c[k:k+8]
 w=(sum(B)/len(B)-sum(A)/len(A))if len(A)>=3 and len(B)>=3 else 0
 return k if(v>.055 and w>.04)or v>.15 else None
def W(a,b,k,e):
 m=len(a)
 def s(j):
  w=None
  for z in(4,8,16,32):
   if j-z<0 or j+z>m:continue
   x=M(a[j:j+z]);y=M(a[j-z:j]);w=z
   if x-y>=3:break
  return None if w is None else M(b[j:j+w])-M(b[j-w:j])
 h=s(k);t=.02 if h is None else max(.02,.2*h);j=k;f=0
 while j>0:
  v=s(j)
  if v is None:return 0
  if v>t:f=0
  else:
   f+=1
   if f==3:return j+3
  j-=1
 return 0
def T(a,c,o,k):
 A=M(c[o:o+5]);B=M(c[-5:]);t=B-A
 if t<=.05:return True
 l=A+.25*t;u=B-.25*t;d=c[o:];n=sum(1 for x in d if l<x<u)/max(1,len(d))
 g=c[-8:];e=c[-16:-8]if len(c)>=16 else c[:8]
 F=M(g)-M(e);y=a[len(a)-len(g):]
 if len(y)>=2 and y[-1]>y[0]:
  nq=len(y);mt=sum(y)/nq;me=sum(g)/nq;N=sum((y[i]-mt)*(g[i]-me)for i in range(nq));E=sum((x-mt)**2 for x in y);R=N/E if E>0 else 0
 else:R=0
 return n<=.3 and F<=.1 and R<=.015
def R(a,c,o,k):
 d=c[max(0,o-8):o]
 if len(d)<3:return False
 h=M(d);e=c[k:]
 if len(e)<3:return False
 g=M(e[-8:])if len(e)>=8 else M(e)
 for s in range(0,max(0,o-7)):
  w=c[s:s+8]
  if len(w)<8 or a[s+7]-a[s]<5:continue
  v=M(w)
  if abs(v-g)<=.05 and v-h>.12:return True
 return False
def U(a,b,c,e):
 m=len(a)
 for n in(5,4,3,2):
  s=m-n
  if s<1:continue
  d=b[max(0,s-8):s]
  if len(d)<3:continue
  h=M(d);t=b[s:]
  if M(t)<=h+.15:continue
  v=[i for i in range(s,m)if b[i]>h+.15]
  if len(v)<2 or len(v)>5:continue
  if b[-1]<b[v[0]]-.05:return'no_change',None
  y=M([b[i]for i in v])
  for w in range(0,max(0,s-7)):
   z=b[w:w+8]
   if len(z)<8 or a[w+7]-a[w]<5:continue
   x=M(z)
   if abs(x-y)<=.05 and x-h>.12:return'no_change',None
  z=(a[v[0]-1]+a[v[0]])/2
  return('insufficient_data',None)if a[-1]-z<7 else('no_change',None)
 return'no_change',None
def C(t,v):
 n=len(t);L=[]
 for x in v:L.append(math.log10(x)if x>0 and math.isfinite(x)else None)
 V=sorted(x for x in L if x is not None);F=None
 if len(V)>=2:
  g=0;b=-1
  for i in range(len(V)-1):
   d=V[i+1]-V[i]
   if d>g:g,b=d,i
  if b>=0:
   x=V[b];h=M(V[b+1:]);w=[10**y for y in L if y is not None and y<=x];z=sum(1 for y in L if y is not None and y<=x)
   if g>=.15 and M(w)<=.15 and 10**x<=.3 and 10**x<=.45*(10**h) and z<=.6*len(V) and z>3:
    y=[t[i]for i in range(n)if L[i]is not None and L[i]<=x];u=[t[i]for i in range(n)if L[i]is not None and L[i]>x]
    if not(y and u and max(y)<min(u) and len(u)>=15 and u[-1]-u[0]>=14):F=x
 A=[i for i in range(n)if L[i] is not None and(F is None or L[i]>F)]
 if not A:return'insufficient_data',None
 if len(A)<15 or t[A[-1]]-t[A[0]]<14:return'insufficient_data',None
 G=set()
 for k in range(1,len(A)-1):
  i,j,l=A[k-1],A[k],A[k+1];a,b,c=L[i],L[j],L[l]
  if a is None or b is None or c is None:continue
  if abs(b-a)>.8 and abs(b-c)>.8 and abs(a-c)<=.3:G.add(j)
 a=[t[i]for i in A if i not in G];b=[L[i]for i in A if i not in G];m=len(a)
 if m<7:return'insufficient_data',None
 c=p(b);d=q(b);k5=max(3,m//5);e=M(c[:k5]);f=M(c[-k5:]);s=S(a,b,c,d,e,f)
 if s is not None:return'spike_recovery',s
 k=D(a,c)
 if k is None:return U(a,b,c,e)
 o=W(a,d,k,e)
 if T(a,c,o,k):
  if R(a,c,o,k):return'no_change',None
  return'step_stable',(a[k-1]+a[k])/2
 return'sustained_rise',(a[o-1]+a[o])/2 if o>0 else a[0]
def main():
 I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 F=sorted(f for f in os.listdir(I)if f.endswith('.in'));os.makedirs(O,exist_ok=True)
 for f in F:
  d=json.loads(open(os.path.join(I,f)).readline());l,o=C(d['timestamps'],d['values'])
  open(os.path.join(O,f[:-3]+'.out'),'w').write(json.dumps({'label':l,'onset_time':round(o,4)if o is not None else None})+'\n')
main()
