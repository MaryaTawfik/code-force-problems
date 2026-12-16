for _ in range(int(input())):
    n=int(input())
    arr=[int(x) for x in input().split()]
    for i in range(1,n):
        if arr[i]%arr[0]!=0:
            print("NO")
            break
    else:
        print("YES")
   