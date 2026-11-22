import math
for _ in range(int(input())):
    n=int(input())
    lis=list(map(int, input().split()))
    newlis=[x for x in lis if x%2==0]+[y for y in lis if y%2!=0]
    c=0
    for i in range(n):
        for j in range(i+1,n):
            if math.gcd(newlis[i],2*newlis[j])>1:
                c+=1
    print(c)