import math
a,b=map(int,input().split())
k=0
for i in range(1,b+1):
    k += i
print(math.gcd(a,k))