n=int(input())
cap=[]
pas=0
for _ in range(n):
    a,b=list(map(int, input().split()))
    pas+=b-a
    cap.append(pas)
print(max(cap))
    