import sys,os
from bisect import bisect_left as B
def f(s):#LIS patience sort
 a=list(map(int,s.split()));i=1;r=[]
 for _ in range(a[0]):
  n=a[i];i+=1;d=[]
  for x in a[i:i+n]:
   j=B(d,x)
   if j==len(d):d.append(x)
   else:d[j]=x
  i+=n;r.append(str(len(d)))
 return'\n'.join(r)
if os.path.isdir('/input')and os.listdir('/input'):
 os.makedirs('/output',exist_ok=1)
 for n in os.listdir('/input'):
  if n.endswith('.in'):open('/output/'+n[:-3]+'.out','w').write(f(open('/input/'+n).read()))
else:print(f(sys.stdin.read()))
