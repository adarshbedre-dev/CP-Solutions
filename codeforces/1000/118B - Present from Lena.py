n=int(input())
for i in range(n+1):
    l=[x for x in range(i)]+[y for y in range(i,-1,-1)]
    print((n-i)*'  '+' '.join(map(str, l)))
for j in range(n-1,-1,-1):
    d=[a for a in range(j)]+[b for b in range(j,-1,-1)]
    print((n-j)*'  '+' '.join(map(str, d)))