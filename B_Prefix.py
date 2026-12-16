for _ in range(int(input())):
    n = int(input())
    a = [int(x) for x in input().split()]

    # First element a[0] cannot be changed
    # Initial set of prefix sums only contains a[0]
    current_sums = {a[0]}
    ans = a[0]

    # Process each element starting from index 1 (second element)
    for i in range(1, n):
        next_sums = set()
        for s in current_sums:
            # 3 possible values for a[i]
            v1 = a[i] - s
            v2 = a[i]
            v3 = a[i] + s

            # Track the maximum array element seen overall
            ans = max(ans, v1, v2, v3)

            # Add new resulting prefix sums to the next set
            next_sums.add(a[i])          # s + (a[i] - s)
            next_sums.add(s + a[i])      # s + a[i]
            next_sums.add(2 * s + a[i])  # s + (a[i] + s)

        current_sums = next_sums

    print(ans)