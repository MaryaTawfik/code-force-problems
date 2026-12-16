# 2 2 1 3 2 k=5
#     l  l r  
# intialsum=10
# 10-2+5-2+5-1+5-3+5-2+5=25


# for _ in range(int(input())):
#     n,q=map(int,input().split())
#     arr = list(map(int,input().split()))
#     intialsum=sum(arr)
#     for _ in range(q):
#         l,r,k=map(int,input().split())
#         total=intialsum
#         while r <= n and l <=r:
#             total-=arr[l-1]
#             total+=k
#             l+=1
#         print("YES") if total %2 !=0 else print("NO")


# 2 2 1 3 2 4 5
#     l     r
# comulative=[2,4,5,8,10,14,19] 
# total= 19       l       r
# 3 6 2
# l r k
# r=2+2+1+3+2+4=14-4
# r-l+1 
# 5-2+1=4




for _ in range(int(input())):
    n,q=map(int,input().split())
    arr = list(map(int,input().split()))
    prefix_sum=[0]*(n+1)
    # print(prefix_sum)
    for i in range(1,len(prefix_sum)):
        prefix_sum[i]=prefix_sum[i-1]+arr[i-1]
    # print(prefix_sum)
    # total=prefix_sum[-1]
    for _ in range(q):
        total=prefix_sum[-1]
        l,r,k=map(int,input().split())
        unwanted=prefix_sum[r]-prefix_sum[l-1]
        size=r-l+1
        total=total - unwanted +(size*k)
        print("YES") if total %2 !=0 else print("NO")














# for _ in range(int(input())):
#     n,q=map(int,input().split())
#     arr=[int(x) for x in input().split()]
#     prefix_sum=[0]*(n+1)
#     for i in range(1,len(prefix_sum)):
#         prefix_sum[i] = prefix_sum[i-1]+arr[i-1]
#     total=prefix_sum[-1]

#     for _ in range(q):
#         l,r,k=map(int,input().split())
#         sub=prefix_sum[r]-prefix_sum[l-1]
#         size=r-l+1
#         total = total-sub + (k*size)
#         if total%2!=0:
#             print("YES")
#         else:
#             print("NO")
#         total=prefix_sum[-1]
    


    # total1=sum(arr)
    # total=sum(arr)



    # for _ in range(q):
    #     l,r,k=map(int,input().split())
    #     while l <= r:
    #         total-=arr[l-1]
    #         total+=k
    #         l+=1
    #     if total %2 != 0:
    #         print("YES")
    #     else:
    #         print("NO")
    #     total=total1
        
            
