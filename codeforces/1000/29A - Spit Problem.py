n=int(input())
lis=[]
for _ in range(n):
    c,d=list(map(int, input().split()))
    lis.append([c+d,c,d])
found=False
for i in range(n):
    for j in range(i+1,n):
        if lis[i][0]==lis[j][1] and lis[j][0]==lis[i][1]:
            print('YES')
            found=True
            break
    if found:
        break
if not found:
    print('NO')  