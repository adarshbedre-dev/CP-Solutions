word=input()
j=0
for i in word:
    if i.islower()==True:
        j+=1
lenn=len(word)-j
if j>=lenn:
    print(word.lower())
else:
    print(word.upper())