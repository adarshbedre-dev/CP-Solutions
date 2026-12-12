for _ in range(int(input())):
    n,h,m=list(map(int, input().split()))
    a=[list(map(int,input().split())) for _ in range(n)]
    diff=[[i[0]-h,i[1]-m] for i in a]
    for t in diff:
        if t[0]>0 and t[1]<0:
            t[0]=t[0]-1
            t[1]=60+t[1]
        elif t[0]<0 and t[1]>=0:
            t[0]=24+t[0]
        elif t[0]<=0 and t[1]<0:
            t[0]=23+t[0]
            t[1]=60+t[1]
    print(*min(diff, key=lambda x:(x[0],x[1])))