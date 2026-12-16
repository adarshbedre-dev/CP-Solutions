s=input()
t='hello'
i=0
for ch in s:
    if i<len(t) and ch==t[i]:
        i+=1
print('YES' if i==len(t) else 'NO')