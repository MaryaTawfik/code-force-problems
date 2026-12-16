t = int(input())

for _ in range(t):
    n, l, r = map(int, input().split())
    
    a = []
    possible = True
    
    for i in range(1, n + 1):
        # Smallest multiple of i that is >= l
        val = ((l + i - 1) // i) * i
        
        if val > r:
            possible = False
            break
        a.append(val)
    
    if possible:
        print("YES")
        print(*a)
    else:
        print("NO")