for _ in range(int(input())):
    s=list(input())
    if s[0] == s[-1]:
        print("".join(s))
    else:
        s[0] = s[-1]
        print("".join(s))
        
   