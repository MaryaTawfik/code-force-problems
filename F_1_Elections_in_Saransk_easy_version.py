import sys

def solve():

    MAX_A = 500005
    spf = list(range(MAX_A))
    for i in range(2, int(MAX_A**0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, MAX_A, i):
                if spf[j] == j:
                    spf[j] = i

    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return
    
    t = int(data[0])
    idx = 1
    
    out = []
    MOD = 10**9 + 7
    
    for _ in range(t):
        n = int(data[idx])
        x = int(data[idx+1])
        idx += 2
        
     
        a = [int(data[idx + i]) for i in range(n)]
        idx += n

        prime_v_sum = {}
        
        for num in a:
            temp = num
            while temp > 1:
                p = spf[temp]
                count = 0
                while temp % p == 0:
                    count += 1
                    temp //= p
                if p in prime_v_sum:
                    prime_v_sum[p] += count
                else:
                    prime_v_sum[p] = count
        

        ans = 1
        for p in prime_v_sum:
            ans = (ans * (1 + prime_v_sum[p])) % MOD
            
        out.append(str(ans))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()