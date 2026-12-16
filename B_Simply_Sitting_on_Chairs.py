t=int(input())
for _ in range(t):
    n=int(input())
    p=list(map(int,input().split()))
    # print(p)
    # ans=0
    forward=0
    backward=0
    for i in range(len(p)):
        if p[i] > i+1:
            forward+=1
        else:
            backward+=1
    print(len(p)-forward)


# 4 3 2 5 1
# 1 2 3 4 5
# idx 1 2 3 4 5
# val 4 3 2 5 1
# 4>1 val>idx F
# 3>2 val>idx F
# 2<3 val<idx B
# 5>4 val>idx F
# 1<6 val<idx B

