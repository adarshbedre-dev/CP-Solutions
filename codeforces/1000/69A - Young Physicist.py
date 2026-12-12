from collections import Counter
n=int(input())
lis=list(map(int, input().split()))
for _ in range(n-1):
    b=list(map(int, input().split()))
    lis=[lis[i]+b[i] for i in range(3)]
ctr=Counter(lis).most_common()
print('YES' if ctr[0][0]==0 and ctr[0][1]==3 else 'NO')