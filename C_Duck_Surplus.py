t = int(input())
out = []

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    
    ans = a[0]
    for x in a[1:]:
        if x < ans:
            ans += x
        else:
            ans = x
            
    out.append(str(ans))

print('\n'.join(out))