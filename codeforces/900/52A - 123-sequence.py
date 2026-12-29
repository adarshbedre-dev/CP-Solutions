from collections import Counter
n=int(input())
lis=list(map(int, input().split()))
ctr= Counter(lis)
print(sum(ctr.values())-ctr.most_common(1)[0][1])
