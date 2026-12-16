for _ in range(int(input())):
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
    p=0
    b=k
    count=0
    while b < n and p<n:
        if arr[p] == 0:
            p=b+k
            b=b+k
        elif p == b and arr[p] == 0:
            p = b+k
            b=b+k

        elif p == b and arr[p] != o:
            count +=1
            p=b+k
            b+=k
        else:
            p+=1

    print(count)
