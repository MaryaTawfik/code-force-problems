import itertools
for _ in range(int(input())):
    n,j,k=[x for x in input().split()]
    n_=list(n)
    perms=itertools.permutations(n_)
    row=[]
    for p in perms:
        row.append(p)
    one=row[int(j)-1]
    two=row[int(k)-1]
    print(one)
    print(two)
    p1,p2=0,0
    a,b=0,0
    while p1 < len(one) or p2 <len(two) :
        if one[p1] in two:
            if p1 == p2:
                a += 1
            else:
                b += 1
        p1 += 1
        p2 += 1
    # print(a,b)
    # given=[]
    # giv=[[1,2],[1,2,3],[1,2,3,4]]
    # for i in giv:
    #     row=[]
    #     perms=itertools.permutations(i)
    #     for p in perms:
    #         row.append(p)
    #     given.append(row)
    # print(given)
            