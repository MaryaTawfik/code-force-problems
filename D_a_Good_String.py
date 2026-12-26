def solve(s, c='a'):
    if len(s) == 1:
        return 0 if s == c else 1

    mid = len(s) // 2
    left = s[:mid]
    right = s[mid:]
    nxt = chr(ord(c) + 1)

    cost_left = (mid - left.count(c)) + solve(right, nxt)
    cost_right = (mid - right.count(c)) + solve(left, nxt)

    return min(cost_left, cost_right)


t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()
    print(solve(s, 'a'))