

for _ in range(int(input())):
    n,k=[int(x) for x in input().split()]
    s=list(input())
    count=0
    for i in range(0,n,k):
        x=s[i : i+k]
        if "0" not in x:
            count += 1
    print(count)
