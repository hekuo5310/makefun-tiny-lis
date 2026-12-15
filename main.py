from bisect import*
import os
f=os.listdir('/input')[0]
a=iter(map(int,open('/input/'+f).read().split()))
w=open('/output/'+f[:-2]+'out','w').write
for _ in range(next(a)):
 p=[]
 for x in[next(a)for _ in range(next(a))]:p[(i:=bisect_left(p,x)):i+1]=[x]
 w(f'{len(p)}\n')
