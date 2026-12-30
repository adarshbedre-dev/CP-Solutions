for _ in range(int(input())):
    n,a,b=list(map(int, input().split()))
    if b>n//2 and a<=n//2:
        la=[x for x in range(n//2+1,n+1)]+[a]
        la.remove(b)
        lb=[x for x in range(1,n//2+1)]+[b]
        lb.remove(a)
        print(*(la+lb))
    elif b==n//2 and a==b+1:
        l=[x for x in range(n,0,-1)]
        print(*l)
    else:
        print(-1)