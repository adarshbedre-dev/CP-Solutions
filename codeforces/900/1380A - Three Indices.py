for _ in range(int(input())):
    n=int(input())
    p=list(map(int, input().split()))
    found=False
    for i in range(1,n-1):
        if min(p[:i])<p[i]>min(p[i+1:]):
            print('YES')
            print(p.index(min(p[:i]))+1,p.index(p[i])+1,p.index(min(p[i+1:]))+1)
            found=True
            break
    if not found:
        print('NO')
