def solve():
    n,x=map(int,input().split())
    count=0

    for i in range(2,n+1):
        # print(x/i)
        if x%i == 0 or i%x ==0 :
            count += 1
    print(count)

solve()