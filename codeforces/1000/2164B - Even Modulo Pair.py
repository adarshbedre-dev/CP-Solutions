for _ in range(int(input())):
    n=int(input())
    lis=list(map(int,input().split()))
    found=False
    for i in range(n):
        for j in range(i+1,n):
            if lis[i]<lis[j] and (lis[j]%lis[i])%2==0:
                print(lis[i],lis[j])
                found=True
                break
        if found:
            break
    if not found:
        print(-1)
