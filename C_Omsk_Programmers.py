import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        a = int(data[idx])
        b = int(data[idx+1])
        x = int(data[idx+2])
        idx += 3

        chain_a = []
        curr, steps = a, 0
        chain_a.append((curr, steps))
        while curr > 0:
            curr //= x
            steps += 1
            chain_a.append((curr, steps))
            
        chain_b = []
        curr, steps = b, 0
        chain_b.append((curr, steps))
        while curr > 0:
            curr //= x
            steps += 1
            chain_b.append((curr, steps))
            
        min_ops = abs(a - b)
        
        for val_a, steps_a in chain_a:
            for val_b, steps_b in chain_b:
            
                current_cost = steps_a + steps_b + abs(val_a - val_b)
                if current_cost < min_ops:
                    min_ops = current_cost
                    
        out.append(str(min_ops))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()