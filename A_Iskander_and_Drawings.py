import math
for _ in range(int(input())):
    n=int(input())
    s=input()
    # arr=sorted((input().split('*')))
    # print(arr)
    zmax=0
    i=0
    while i < n:
        count=0
        while i<n and  s[i]=='#':
            count+=1
            i+=1
        zmax=max(zmax,count)
        i+=1
    print(math.ceil(zmax/2))

