import os
f=os.listdir('/input')[0]
d=open('/input/'+f).read().split()
R,C,T=map(int,d[:3])
r=[int(x[::-1].replace('.','0').replace('#','1'),2)for x in d[3:3+R]]
M=(1<<C)-1
def A(p,q,s):return p^q^s,(p&q)|(s&(p^q))
for _ in range(T):
 n=[]
 for i in range(R):
  a=r[i-1]if i else 0;b=r[i];c=r[i+1]if i+1<R else 0
  s1,c1=A(a<<1,a,a>>1);s2,c2=A(b<<1,b>>1,c<<1);s3,c3=A(c,c>>1,0)
  o=s1^s2^s3;k=(s1&s2)|(s3&(s1^s2));s=c1^c2^c3;y=(c1&c2)|(c3&(c1^c2))
  n.append((s^k)&~(y^(s&k))&~(y&(s&k))&(o|b)&M)
 r=n
os.makedirs('/output',exist_ok=True)
o='/output/'+f.rsplit('.',1)[0]+'.out'
open(o,'w').write('\n'.join(bin(x)[2:].zfill(C)[::-1].translate({48:46,49:35})for x in r)+'\n')
os.chmod(o,0o644)
