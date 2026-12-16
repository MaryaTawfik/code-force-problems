import sys

def solve():

    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    iterator = iter(input_data)
    
    num_test_cases = int(next(iterator))
    out = []
    
    for _ in range(num_test_cases):
        n = int(next(iterator))
        q = int(next(iterator))
        s = next(iterator)
        
 
        pref = [0] * n
        for i in range(n - 1):
          
            b_curr = int(s[i]) ^ (i % 2)
            b_next = int(s[i+1]) ^ ((i + 1) % 2)
            

            pref[i + 1] = pref[i] + (1 if b_curr != b_next else 0)
            
        
        for _ in range(q):
            l = int(next(iterator)) - 1 
            r = int(next(iterator)) - 1 
            k = int(next(iterator))

            if l == r:
                out.append("YES")
                continue
            transitions = pref[r] - pref[l]
            ops_needed = (transitions + 1) // 2
            
            if ops_needed <= k:
                out.append("YES")
            else:
                out.append("NO")
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == '__main__':
    solve()