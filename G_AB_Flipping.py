for _ in range(int(input())):
    n=int(input())
    s=input()
    #firsta and lastb
    firsta = s.find('A')
    lastb = s.rfind('B')
    # print(firsta)
    # print(lastb)
    if firsta < lastb and lastb != -1 and firsta!=-1:
        ans=lastb - firsta
        print(ans)
    else:
        print(0)
    # if firsta == -1 or lastb == -1 or lastb < firsta:
    #     print(0)
    # else:
    #     print(lastb-firsta)
    # arr.index(a)