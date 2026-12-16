from collections import Counter
s=Counter(input())
# print(s)
if s['-']%2 == 0 and s['+'] %2== 0:
    print('Yes')
else:
    print('No')
