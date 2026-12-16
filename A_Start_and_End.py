for _ in range(int(input())):
    n=int(input())
    s=input()
    left,right=0,n-1
    while left < right:
        if s[left] != s[right]:
            left += 1
            right -= 1
        else:
            break
    if left > right:
        print(0)
    else:
        print(right-left+1)