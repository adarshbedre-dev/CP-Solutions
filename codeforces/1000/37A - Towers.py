from collections import Counter
n=int(input())
lis=list(map(int,input().split()))
ctr=Counter(lis)
m=ctr.most_common()
print(m[0][1],len(m))