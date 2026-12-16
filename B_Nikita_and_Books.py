for _ in range(int(input())):
    n=int(input())
    arr=[int(x) for x in input().split()]
    prefix=[0]*(n+1)
    arthimatic=[i for i in range(1,n+1)]
    prefix_arth=[0]*(n+1)
    # print(prefix)
    for i in range(1,n+1):
        prefix[i]=prefix[i-1]+arr[i-1]
        prefix_arth[i]=prefix_arth[i-1]+arthimatic[i-1]
        
    # print(prefix)
    # arthimatic=[i for i in range(n+1)]
    for i in range(n+1):
        if prefix_arth[i]>prefix[i]:
            print("NO")
            break
    else:
        print("YES")

       