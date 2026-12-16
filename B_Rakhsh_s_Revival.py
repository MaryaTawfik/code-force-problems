for _ in range(int(input())):
    n,m,k=map(int,input().split())
    s=list(input())
    ans=0
    zero=0
    skip=0
    for i in range(n):
        if i<skip:
            continue
        if s[i] == '1':
            zero=0
        else:
            zero += 1
        if zero == m :
            skip = i+k
            ans += 1
            zero = 0
    print(ans)
        