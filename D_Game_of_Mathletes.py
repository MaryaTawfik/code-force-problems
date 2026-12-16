for _ in range(int(input())):
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
    start , end = 0,n-1
    score=0
    arr.sort()
    while start < end:
        if arr[start]+arr[end] ==k:
            score+=1
            start += 1
            end -=1
        elif arr[start]+arr[end] > k:
            end -=1
        else:
            start += 1
    print(score)