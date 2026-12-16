from collections import Counter
for _ in range(int(input())):
    n=int(input())
    s=input()
    s_=Counter(s)
    count=0
    for key ,val in s_.items():
        count+=1+val
    print(count)