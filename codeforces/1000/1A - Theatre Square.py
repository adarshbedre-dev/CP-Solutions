n,m,a=list(map(int, input().split()))
fn=n//a
fm=m//a
if n%a!=0:
    fn+=1
if m%a!=0:
    fm+=1
print(fn*fm)
