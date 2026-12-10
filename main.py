from bisect import*;b=bisect
a=map(int,open(0).read().split()[1:])
for n in a:
 for _,x in zip(l:=[9e9]*n,a):l[b(l,x-1)]=x
 print(b(l,3e9))