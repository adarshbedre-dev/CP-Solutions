contestants=list(map(int, input().split()))
score=list(map(int, input().split()))
score.sort(reverse=True)

k=contestants[1]-1
progressed=0
for i in range(contestants[0]):
    if score[i]==0:
        continue
    if score[i]>=score[k]:
        progressed+=1

print(progressed)