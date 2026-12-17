for _ in range(int(input())):
    a,b=list(map(int,input().split()))
    c,d=list(map(int,input().split()))
    x=len(str(a))+b
    y=len(str(c))+d
    if x>y:
        print('>')
    elif x<y:
        print('<')
    else:
        if str(a) + "0"*b > str(c) + "0"*d:
          print(">")
        elif str(a) + "0"*b < str(c) + "0"*d:
          print("<")
        else:
         print("=")
        
    