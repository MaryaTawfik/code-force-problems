for _ in range(int(input())):
    n, m = [int(x) for x in input().split()]
    a = [int(x) for x in input().split()]
    b = [int(x) for x in input().split()]
    
    total = 0
    depth = 0  # Fixed spelling
    
    visited = [False for _ in range(n + 1)]
    pos = [0 for _ in range(n + 1)]
    
    for i in range(n):
        pos[a[i]] = i + 1
        
    for x in b:  # Changed loop variable to 'x' to prevent variable shadowing
        if visited[x]:
            total += 1
        else:
            p = pos[x]
            k = p - 1
            total += 2 * k + 1
            
            for j in range(depth, p):  # Used 'j' instead of 'i'
                visited[a[j]] = True
                
            depth = p  # Now updates correctly!
            
    print(total)