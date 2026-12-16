for _ in range(int(input())):
    n,k=map(int,input().split())
    arr=sorted([int(x) for x in input().split()],reverse=True)
    discounts=sorted([int(x) for x in input().split()])
   
    idx=0
    sum=0
    for i in discounts:
        if idx+i >n:
            break
        for j in range(idx,idx+i-1):
            sum += arr[j]
        
        idx+=i
    while idx <n:
        sum += arr[idx]
        idx+=1
    print(sum)

        















18 3 7 2 9
3 1 1
18 3 7 18+7
18 7 2 
18 2 9
18 9 7
count = 18+9
18 9 7 3 2
1 1 3
1 2 6 3 3 4
6  4 3 3 2 1
5
16+1


