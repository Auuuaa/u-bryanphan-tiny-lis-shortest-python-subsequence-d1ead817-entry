from bisect import*
from glob import*
for f in glob('/input/*'):
 d=map(int,open(f).read().split())
 w=open(f.replace('in','out'),'w').write
 for _ in' '*next(d):
  p=[]
  for _ in' '*next(d):
   x=next(d);i=bisect_left(p,x);p[i:i+1]=x,
  w(f'{len(p)}\n')