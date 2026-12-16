t=int(input())
for _ in range(t):
    n,k = map(int,input().split())
    lst=[int(x) for x in input().split()]
    if k >=2:
        print("YES")
        # print(k)
    else:
        for i in range(1,n):
            if lst[i-1]>lst[i]:

                print("NO")
                break
        else:
            print("YES")


