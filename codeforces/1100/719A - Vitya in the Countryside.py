weight=list(map(int, input().split()))
a=weight[0]
b=weight[1]
year=0
while a<=b:
    a*=3
    b*=2
    year+=1
print(year)
