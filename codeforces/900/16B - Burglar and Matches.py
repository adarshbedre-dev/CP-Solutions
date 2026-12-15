n,m=list(map(int, input().split()))
d=[list(map(int,input().split())) for _ in range(m)]
d.sort(key=lambda x: x[1], reverse=True)
matches=0
i=0
while n!=0 and i<len(d):
    if d[i][0]>n:
        matches+=(n*d[i][1])
        n=0
    else:
        matches+=(d[i][0]*d[i][1])
        n-=d[i][0]
    i+=1
print(matches)          