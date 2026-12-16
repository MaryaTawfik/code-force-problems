from collections import Counter

for _ in range(int(input())):
    n, m = map(int, input().split())
    p = input()
    q = input()
    pe = Counter(p)
    qe = Counter(q)
    remaining = pe - qe
    if remaining == Counter("six") and all(pe[char] >= qe[char] for char in qe):
        print("YES")
    else:
        print("NO")