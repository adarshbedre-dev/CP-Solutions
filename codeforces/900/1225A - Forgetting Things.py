a,b=list(map(int, input().split()))
if b-a==0:
    print(a*10,a*10+1)
elif b-a==1:
    print(b*10-1,b*10)
elif a==9 and b==1:
    print(a,10)
else:
    print(-1)