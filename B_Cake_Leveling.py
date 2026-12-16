# for _ in range(int(input())):
#     n=int(input())
#     arr=[int(x) for x in input().split()]
#     ans=[]
#     ps=0
#     zmin=float("inf")
#     for i in range(n):
#         ps+=arr[i]
#         av=ps//(i+1)
#         zmin=min(av,zmin)
#         ans.append(zmin)
#     print(*ans)











#        |
#   |    | |
# | |    | | |
# | |    | | |
# 2 3    4 3 2


# 2 2 2 2 2


# cream/i<= h
for _ in range(int(input())):
    n=int(input())
    arr=[int(x) for x in input().split()]
    zsum=0
    zmin=float("inf")
    ans=[]
    for i in range(n):
        zsum+=arr[i]
        av=zsum//(i+1)
        zmin=min(zmin,av)
        ans.append(zmin)
    print(*ans)