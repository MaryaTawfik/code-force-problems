for _ in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    if arr.count(0) < 2:
        print (-1)
    else:
        if arr[0] == 0 and arr[-1] == 0:
            print(0)
        elif (arr[0] == 0 and arr[-1]!= 0) or (arr[0] != 0 and arr[-1]==0):
            print(1)
        else:
            print(2)
        
        
       
