import os,bisect
for n in os.listdir('/input'):
 a=[*map(int,open('/input/'+n).read().split())];i=1;r=''
 for _ in[0]*a[0]:
  p=list()
  for x in a[i+1:i+a[i]+1]:
   j=bisect.bisect_left(p,x);p[j:j+1]=x,
  i+=a[i]+1;r+=f'{len(p)}\n'
 open('/output/'+n[:-2]+'out','w').write(r)
