# n,m=map(int,input().split())
# arr=sorted(list(map(int,input().split())))

# min_=float('inf')
# left,right=0,n-1
# while right < m and left < right:
#     min_=min(min_,arr[right]-arr[left])
    
#     right+=1
#     left+=1
# print(min_)







#10 12 10 7 5 22
# 5 7 10 10 20 22
  


n,m=map(int,input().split())
arr=sorted(list(map(int,input().split())))
l=0
r=n-1
zmin=float('inf')
while l<=r and r<m:
    if arr[r]-arr[l]<zmin:
        zmin=arr[r]-arr[l]
       
    l+=1
    r+=1
print(zmin)


