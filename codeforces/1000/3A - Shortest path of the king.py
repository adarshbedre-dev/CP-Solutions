s=input()
t=input()
d={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6,'g':7,'h':8}
ad=d[s[0]]-d[t[0]]
nd=int(s[1])-int(t[1])
print(max(abs(ad),abs(nd)))
if ad==0:
    for _ in range(abs(nd)):
        print('D' if nd>0 else 'U')
elif nd==0:
    for _ in range(abs(ad)):
        print('L' if ad>0 else 'R')
else:
    for _ in range(min(abs(ad),abs(nd))):
        if nd<0:
            print('LU' if ad>0 else 'RU')
        else:
            print('LD' if ad>0 else 'RD')
    for _ in range(abs(abs(ad)-abs(nd))):
        if abs(nd)<abs(ad): 
            print('L' if ad>0 else 'R')
        else:
            print('U' if nd<0 else 'D')

