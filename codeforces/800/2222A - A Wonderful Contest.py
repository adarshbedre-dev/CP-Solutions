no=int(input())
for _ in range(no):
    n=int(input())
    a=list(map(int, input().split()))
    if 100 in a:
        print('YES')
    else:
        print('NO')