# Read all inputs from standard input
import math

data = []
while True:
    try:
        line = input().strip()
        if line:
            data.append(line)
    except EOFError:
        break

if data:
    t = int(data[0])
    idx = 1
    out = []
    
    for _ in range(t):
        n_c = data[idx].split()
        n = int(n_c[0])
        c = n_c[1]
        s = data[idx + 1]
        idx += 2
        if c == 'g':
            out.append("0")
            continue
        double_s = s + s
        max_wait = 0
        last_g_idx = -1
        for i in range(2 * n - 1, -1, -1):
            if double_s[i] == 'g':
                last_g_idx = i
            if i < n and double_s[i] == c:
                wait_time = last_g_idx - i
                if wait_time > max_wait:
                    max_wait = wait_time
                    
        out.append(str(max_wait))
        
    print('\n'.join(out))