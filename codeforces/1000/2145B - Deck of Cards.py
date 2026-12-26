from collections import Counter
for _ in range(int(input())):
    n,k=list(map(int,input().split()))
    d={'0':0,'1':0,'2':0}
    d.update(dict(Counter(input())))    
    plus=n-d['0']-d['1']
    diff=plus-2*d['2']
    if n==k:
        print('-'*n)
    elif diff<=0:
        print('-'*d['0']+'?'*plus+'-'*d['1'])
    else:
        print('-'*d['0']+'?'*d['2']+'+'*diff+'?'*d['2']+'-'*d['1'])

    