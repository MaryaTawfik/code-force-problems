import sys
import math

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        n = int(data[idx])
        x = int(data[idx+1])
        y = int(data[idx+2])
        idx += 3
        
        # Read the permutation (1-based mapping)
        p = [int(v) for v in data[idx : idx + n]]
        idx += n
        
        g = math.gcd(x, y)
        
        possible = True
        for i in range(n):
            # 1-based index is (i + 1), and the value is p[i]
            # We check if (i + 1) is congruent to p[i] modulo g
            if (i + 1) % g != p[i] % g:
                possible = False
                break
                
        if possible:
            out.append("YES")
        else:
            out.append("NO")
            
    print('\n'.join(out))

if __name__ == '__main__':
    solve()