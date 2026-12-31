for _ in range(int(input())):
    n=int(input())
    if n%2!=0:
        print('1 '*n)
    elif n==1:
        print('1')
    else:
        print(1,3,'2 '*(n-2))