t = int(input())

for _ in range(t):
    n, k = map(int, input().split())

    # Try all odd: (k - 1) ones + remainder
    rem_odd = n - (k - 1)
    if rem_odd > 0 and rem_odd % 2 == 1:
        print("YES")
        print(*( [1] * (k - 1) + [rem_odd] ))
        continue

    # Try all even: (k - 1) twos + remainder
    rem_even = n - 2 * (k - 1)
    if rem_even > 0 and rem_even % 2 == 0:
        print("YES")
        print(*( [2] * (k - 1) + [rem_even] ))
        continue

    print("NO")