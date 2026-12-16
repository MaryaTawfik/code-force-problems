# t = int(input())

# for _ in range(t):
#     n = int(input())
#     s = input().strip()

#     # Number of groups in the original string
#     groups = 1

#     for i in range(1, n):
#         if s[i] != s[i - 1]:
#             groups += 1

#     best_reduction = 0

#     for i in range(1, n - 1):
#         a = s[i - 1]
#         b = s[i]
#         c = s[i + 1]

#         if a == c and a != b:
#             best_reduction = max(best_reduction, 2)

#         elif a != b and b != c and a != c:
#             best_reduction = max(best_reduction, 1)

#     print(groups - best_reduction)

















