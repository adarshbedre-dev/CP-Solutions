fin = open("input.txt", "r")
fout = open("output.txt", "w")

n=int(fin.readline())
lis=[list(map(int, fin.readline().split())) for _ in range(3)]
for i in lis:
    if n in i:
        i.remove(n)
        n=i[0]
fout.write(str(n))
fin.close()
fout.close()

'''for _ in range(3):
    a,b=list(map(int, input().split()))
    if n==a:
        n=b
    elif n==b:
        n=a
print(n)'''