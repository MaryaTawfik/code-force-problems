from  collections import Counter
n=int(input())
arr=list(map(int,input().split()))
arr.sort()
diff=arr[-1]-arr[0]
counter=Counter(arr)
# zmax1=[]
if counter[arr[-1]]>1:
    zmax1=counter[arr[-1]]
if counter[arr[0]]>1:
    zmax2=counter[arr[0]]

if counter[arr[-1]]>1 or counter[arr[0]]>1:
    zmax=counter[arr[-1]] + counter[arr[0]]
else:zmax=1

print(diff,zmax)
    


