# for _ in range(int(input())):
#     n,k=map(int,input().split())
#     s=input()
#     white=0
#     black=0
#     for i in range(k):
#         if s[i]=="W":
#             white +=1
#         else:
#             black+=1
#     left=0
#     right=k
#     currentblack=black
#     currentwhite=white
#     # print(currentblack,currentwhite)
    
#     while left<=right and right < n:
        
#         if right < n and s[left]==s[right]:
#             left+=1
#         else:
#             if right < n and s[right]=="W" and s [left] == "B":
#                 currentblack -=1
#                 currentwhite +=1
#                 left +=1
#             else:
#                 currentblack +=1
#                 currentwhite -=1
#                 left+=1
#         if currentblack == k:
#             print (0)
#             break
#         if currentblack>black:
#             black=currentblack
#             white=currentwhite
#         right+=1
#     else:
#         print(white)
  




# s=list("BBWWWWBBB")
# print(s)
# ['B', 'B', 'W', 'W', 'W', 'W', 'B', 'B', 'B']
# #                                L        R
# # originalBlack=2
# # orginalwhite=1
# # currentbalck=2-1=1-1=0+1=1+1=2+1=3
# # currentwhite=1+1=2+1=3-1=2-1=1-=0
# # originalBlack<currentbalck:
# #     originalBlack=currentbalck
# #     orginalwhite=currentwhite


for _ in range(int(input())):
    n,k=map(int,input().split())
    s=input()
    # n,k=map(int,input().split())
    black=0
    white=0
    for i in range(k):
        if s[i] == "B":
            black+=1
        else:
            white+=1
    left=0
    right=k
    currentblack=black
    currentwhite=white
    while left <= right and right<n:
        if s[left] == s[right]:
            left+=1
        elif s[left]=="W" and s[right] == "B":
            currentwhite-=1
            currentblack+=1
        else:
            currentblack-=1
            currentwhite+=1
        if currentblack>black:
            currentblack=black
            currentblack=white
        right+=1
    print(white)
