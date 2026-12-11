import os,bisect
f=os.listdir('/input')[0]
s=map(int,open('/input/'+f).read().split())
for _ in range(next(s)):
 b=[]
 for _ in range(next(s)):x=next(s);j=bisect.bisect_left(b,x);b[j:j+1]=x,
 print(len(b),file=open('/output/'+f[:-2]+'out','a'))