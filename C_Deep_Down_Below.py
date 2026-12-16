t = int(input())
for _ in range(t):
    n = int(input())
    caves = []
    for _ in range(n):
        line = list(map(int, input().split()))
        k = line[0]
        monsters = line[1:]
        min_entry_power = 0
        for j in range(k):
            needed = monsters[j] - j + 1
            if needed > min_entry_power:
                min_entry_power = needed

        caves.append((min_entry_power, k))
    caves.sort()
    ans = 0
    gained_power = 0

    for req_power, k in caves:
        if req_power > gained_power + ans:
            ans = req_power - gained_power
        gained_power += k

    print(ans)