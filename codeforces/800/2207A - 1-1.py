t=int(input())
for _ in range(t):
    n=int(input())
    s=list(input())
    
    for i in range(n-2):
        if s[i:i+3]==['1','0','1']:
            s[i+1]='1'
    maxx=sum(map(int, s))
    #print(s)
    
    for j in range(n-2):
        if s[j:j+3]==['1','1','1']:
            s[j+1]='0'
    minn=sum(map(int, s))
    #print(s)
    print(minn, maxx)

        
    


