n=int(input())
total=[]
for _ in range(n):
    s=input()
    f=0
    if s=='Cube':
        f+=6
    elif s=='Tetrahedron':
        f+=4
    elif s=='Octahedron':
        f+=8
    elif s=='Icosahedron':
        f+=20
    else:
        f+=12
    total.append(f)

print(sum(total))
    