import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    if not data:
        return
    
    t = int(data[0])
    results = []
    
    for i in range(1, t + 1):
        x = int(data[i])
        found = False

        for d in range(2, 10):
            product = x * d
            if len(set(str(product))) <= 2:
                results.append(str(d))
                found = True
                break
        
        if found:
            continue
            

        for d in range(1, 10):
            y = d * 11
            product = x * y
            if len(set(str(product))) <= 2:
                results.append(str(y))
                found = True
                break
                
        if found:
            continue
            
   
        for length in range(3, 10):
            if found:
                break
            for d in range(1, 10):
                y = int(str(d) * length)
                if y > 10**9:
                    continue
                product = x * y
                if len(set(str(product))) <= 2:
                    results.append(str(y))
                    found = True
                    break

    print('\n'.join(results))

if __name__ == '__main__':
    solve()