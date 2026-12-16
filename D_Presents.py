n=int(input())
first=list(map(int,input().split()))
# first=[2,3,4,1]
#       [m,n,p,q]
     # [1,2,3,4]+

# second=[4,1,2,3]
#        [1,2,3,4]

second=[0 for i in range(n)]

for i in range(len(first)):
    second[first[i]-1]=i+1
print(*second)
