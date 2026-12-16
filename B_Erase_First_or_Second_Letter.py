for _ in range(int(input())):
    n=int(input())
    s=input()
    ans=set()
    res=0
    for i in range(n):
        if s[i] not in ans:
            ans.add(s[i])
            res += n-i
    print(res)