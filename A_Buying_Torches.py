import math
for _ in range(int(input())):
    x,y,k=[int(x) for x in input().split()]
    needed = y*k + k 
    ans= (needed -1+(x-1)-1)//(x-1)
    print(ans+k)