t = int(input())
for _ in range(t):
    n, p = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    residents = sorted(zip(b, a))
    total_cost = p
    rem = n - 1
    for cost, cap in residents:
        if rem == 0 or cost >= p:
            break
        take = min(rem, cap)
        total_cost += take * cost
        rem -= take
    total_cost += rem * p
    print(total_cost)