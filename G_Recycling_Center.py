for _ in range(int(input())):
    n,c=map(int,input().split())
    arr=list(map(int,input().split()))
    arr.sort()
    # print(arr)
    l=0
    if arr[0]>c:
        print(len(arr))
        continue
    for i in range (len(arr)):
        if arr[i]>c:
            print(len(arr)-(i+1))
            break
        else:
            arr[i+1]=((2**(i))*arr[i+1])
        
            
    
        
        