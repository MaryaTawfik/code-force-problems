from collections import Counter
n=int(input())
arr=list(map(int,input().split()))
print(len(set(arr)))
arr.reverse()

set_=set()
ans=[]
for i in arr:
    if i not in set_:
        ans.append(i)
        set_.add(i)
    else:
        continue
ans.reverse()
print(*ans)
