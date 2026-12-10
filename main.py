from bisect import*
from glob import*
for f in glob('/input/*'):
 a=map(int,open(f).read().split()).__next__;w=open('/output/'+f[7:-3]+'.out','w').write
 for _ in[0]*a():
  d=[]
  for _ in[0]*a():j=bisect_left(d,x:=a());d[j:j+1]=[x]
  w(f'{len(d)}\n')