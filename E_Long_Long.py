for _ in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    max_sum=sum([abs(x) for x in arr])







    i=0
    count=0
    while i < n:
        if arr[i] <0:
            count+=1
            while  i+1 <len(arr) and arr[i+1]<=0 :
                i+=1
        i+=1

    print(max_sum,count)
    
