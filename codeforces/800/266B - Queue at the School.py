data=list(map(int, input().split()))
seq=list(input())

for _ in range(data[1]):
     i=0
     while i <len(seq)-1:
         if seq[i]=='B' and seq[i+1]=='G':
             seq[i],seq[i+1]=seq[i+1],seq[i]
             i+=2
         else:
             i+=1

seq=''.join(seq)
print(seq)
