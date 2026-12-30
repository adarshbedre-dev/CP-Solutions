num=list(map(int, input().split('+')))
num.sort()
num='+'.join(map(str, num))
print(num)