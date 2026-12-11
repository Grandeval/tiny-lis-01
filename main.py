import os
from bisect import*
f=os.listdir('/input')[0]
d=[*map(int,open('/input/'+f).read().split())]
i=1
o=''
while i<len(d):
 n=d[i];i+=1;a=[]
 for x in d[i:i+n]:
  j=bisect_left(a,x);a[j:j+1]=x,
 i+=n;o+=f'{len(a)}\n'
open('/output/'+f[:-2]+'out','w').write(o)
