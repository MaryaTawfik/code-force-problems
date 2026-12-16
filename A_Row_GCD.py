import math
n,m=map(int,input().split())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
a.sort()
ans=[]
k=0
for i in range(1,n):
    k = math.gcd(k, a[i] - a[0])
for j in range(m):
    ans.append(math.gcd(a[0]+b[j],k))

print(*ans)