for _ in range(int(input())):
    n=int(input())
    arr = [ int(x) for x in input().split()]
    left,right=0,n-1
    if 67 in arr:
        print("YES")
    else:
        print("NO")