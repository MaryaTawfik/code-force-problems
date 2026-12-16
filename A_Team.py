n=int(input())
all=[]
for _ in range(n):
    all.append(list(map(int,input().split())))

counter=0
for i in range(n):
    count=0
    for j in range(3):
        if all[i][j]==1:
            count +=1
    if count>=2:
        counter+=1
print(counter)

