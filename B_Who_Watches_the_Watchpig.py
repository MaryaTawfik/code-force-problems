# for _ in range(int(input())):
#     n,k=map(int,input().split())
#     s=input()
#     if k+k>n:
#         print(-1)
#     else:
#         count=0
#         left=0
#         right=n-k
#         while left <k and right < n:
#             if s[left]=="L":
#                 count += 1
#             left+=1
#             if s[right] == "R":
#                 count+=1
#             right+=1
#         print(count)























#r R  L l k=3 6 4

#   0123 4567 891011 r >=n-k
# # LRLL RRLR LRLR n=12 k=4 n-k=8
for _ in range (int(input())):
    n,k=map(int,input().split())
    s=input()
    if k+k > n:
        print(-1)
    else:
        left=0
        right=n-1
        count=0
        while left<k  and right  >= n-k:
        
            if s[left] == "L":
                count +=1
            left += 1

            if s[right] == "R":
                count+=1
            right -=1
        print(count)
            
        

        

