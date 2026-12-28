for _ in range(int(input())):
    n=int(input())
    found=False
    while n>1:
        if n%2!=0:
            print('YES')
            found=True
            break
        n=n/2
    if not found:
        print('NO')
    