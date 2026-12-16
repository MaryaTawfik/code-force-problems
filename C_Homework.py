for _ in range(int(input())):
    n=int(input())
    a=input()
    m=int(input())
    b=input()
    order=input()
    beg=[]
    end=[]
    for i in range(len(b)):
        if order[i]=="D":
            end.append(b[i])
        else:
            beg.append(b[i])
    beg.reverse()
    res="".join(beg)+"".join(a)+"".join(end)
    print(res)


   