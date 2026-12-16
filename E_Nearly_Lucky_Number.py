from collections import Counter
n=list(input())
s=n.count('7')
f=n.count('4')
if s+f == 7 or s+f ==4:
    print("YES")
else:
    print("NO")

