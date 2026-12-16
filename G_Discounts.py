n=int(input())
arr=sorted([int(x) for x in input().split()],reverse =True)
# print(arr)
m=int(input())
dis=[int(x) for x in input().split()]
pf=[0 for _ in range(n)]
for i in range(n):
    pf[i]=pf[i-1] + arr[i]
# print(pf)
for i in dis:
    ans=pf[i-2] + (pf[-1]-pf[i-1])
    print(ans)
# for i in dis:
#     ans=0
#     for j in range(i-1):
#         ans += arr[j]
#     for k in range(i,n):
#         ans += arr[k]
#     print(ans)