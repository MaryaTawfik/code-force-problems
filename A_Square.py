for _ in range(int(input())):
    arr=list(map(int,input().split()))
    arr_=set(arr)
    if len(arr_)==1:
        print("YES")
    else:
        print("NO")