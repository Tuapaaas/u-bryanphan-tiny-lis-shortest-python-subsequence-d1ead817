from bisect import*;from glob import*
p=glob('/input/*')[0]
a=map(int,open(p).read().split());next(a);o=''
for n in a:
 t=[]
 while n:
  x=next(a);n-=1;t[(j:=bisect_left(t,x)):j+1]=x,
 o+=str(len(t))+'\n'
open('/output/'+p[7:-2]+'out','w').write(o)
