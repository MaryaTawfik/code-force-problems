for _ in range(int(input())):
    s=input()
    u=[]
    l=[]
    res=[]
    for i in range(len(s)):
        if s[i].isupper() and s[i] != "B":
            u.append(i)
            res.append(s[i])
        if s[i].islower() and s[i] != "b":
            l.append(i)
            res.append(s[i])
        if s[i] == "B":
            res.append("")
            if u:
            # res.append("")
                res[u[-1]] = ""
                u.pop()
        if  s[i] == "b":
            res.append("")
            if l:
                res[l[-1]] = ""
                l.pop()
    print("".join(res))