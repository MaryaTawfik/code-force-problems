for _ in range(int(input())):
    n,k=[int(x) for x in input().split()]
    s=input()
    b=0
    w=float('inf')
    for i in range(k):
        if s[i] == 'B':
            b += 1
        else:
            w += 1
    left=0
    ans=b
    right = k-1
    while right < len(s):
        right += 1
        if right >= len(s):
            break
        if s[left] == 'B' and s[right]=='W':

            b-=1
            w += 1
        elif s[left]=='W' and s[right] == "B":
            w -= 1
            b += 1
        left += 1
        ans = max(ans,b)
    print(k-ans)
