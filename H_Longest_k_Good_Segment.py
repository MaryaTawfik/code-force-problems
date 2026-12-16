from collections import defaultdict
n,k=map(int,input().split())
arr=list(map(int,input().split()))
left,right=0,0
l=0
largest=0
unique=defaultdict(int)
for r in range(len(arr)):
    unique[arr[r]]+=1
    if len(unique) > k:
        unique[arr[l]]-=1
        if unique[arr[l]] == 0:
            del unique[arr[l]]
        l+=1
    if largest < r-l+1:
        right=r
        left=l
        largest=r-l+1
        
print(left+1,right+1)
