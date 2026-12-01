a=list(map(int, input()))
b=int(input())
if b==int(''.join(list(map(str,a)))):
    print('OK')
elif len(a)!=len(b):
    print('WRONG_ANSWER')
else:
    a.sort()
    aa=[x for x in a if x!=0]
    c=len(a)-len(aa)
    ans=str(aa[0])+'0'*c+''.join(list(map(str,aa[1:])))
    if int(ans)==b:
        print('OK')
    else:
        print('WRONG_ANSWER')
