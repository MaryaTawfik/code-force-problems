n = int(input())
used = set(map(int, input().split()))

ans = 1
while ans in used:
    ans += 1

print(ans)