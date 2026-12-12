import math

n=int(input())
m=n
i=0
conv=[]
for j in range(2,n):
    while m>0:
        i += m % j
        m //= j
    conv.append(i)
    i=0
    m=n
print(conv)
numera=sum(conv)
denomi=n-2

g=math.gcd(numera,denomi)
print(str(numera//g)+'/'+str(denomi//g))