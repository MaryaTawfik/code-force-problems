for _ in range(int(input())):
    n, k = [int(x) for x in input().split()]
    a = [int(x) for x in input().split()]
    b = [int(x) for x in input().split()]
    
    bound = min(n, k)
    sum_a = 0
    max_b = 0
    ans = 0
    
    for i in range(bound):
        sum_a += a[i]
        max_b = max(max_b, b[i])
        current = sum_a + (k - (i + 1)) * max_b
        ans = max(ans, current)
        
    print(ans)