for _ in range(int(input())):
    n,m =map(int,input().split())
    a=[1] + [int(x) for x in input().split()]
    b=[int(x) for x in input().split()]
    a.sort()
    b.sort()
    p1 , p2 , count =0,0 ,0
    while p1<n and p2 <n:
        if a[p1]<b[p2]:
            count += 1
            p1 +=1
            p2 += 1
        else:
            p2 += 1
    print(n-count)
        
    