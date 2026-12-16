for _ in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    arr.sort()
    diff=(arr[-1]+1)-arr[0]
    print(diff)