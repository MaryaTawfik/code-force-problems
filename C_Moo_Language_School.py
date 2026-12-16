for _ in range(int(input())):
    n,k=map(int,input().split())
    arr = list(map(int, input().strip()))
    # print(arr)
    p=0
    b=k-1
    count=0
    flag=False
    while p<n :
        if arr[p] == 0:
            flag = True
        if p == b:
            if not flag:
                count+=1

            
            b+=k
            flag = False
        
        p+=1
    print(count)
        


# n=8 k=2 8/2
# 10011100
# 1 => [1] 2
# 2=> 3 [4]
# 3=> [5] [6]=>1
# 4=> 7 8
#       p  b   p  b
# [1, 0, 0, 1, 1, 1, 0, 0]