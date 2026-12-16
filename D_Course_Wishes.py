# for _ in range(int(input())):
#     n,k=map(int,input().split())
#     wishes=[int(x) for x in input().split()]
#     courses=[int(x) for x in input().split()]
#     my_dict={i:[] for i in range(1,k+2)}
#     for idx, val in enumerate(courses,start=1):
#         my_dict[val].append(idx)

#     # print(my_dict)
#     ans=[]
#     for i in range(k,0,-1):
#         for c in my_dict[i]:
#             level=i
#             while level < k+1:
#                 ans.append(c)
#                 level+=1
#     print(len(ans))
#     print(*ans)


for _ in range(int(input())):
    n,k=map(int,input().split())
    level=list(map(int,input().split()))
    courses=list(map(int,input().split()))
    my_dict={i:[] for i in range(1,k+2)}
    for idx,val in enumerate(courses,start=1):
        # if val in my_dict:
        my_dict[val].append(idx)

    # print(my_dict)
    ans=[]
    for i in range(k,0,-1):
        for c in my_dict[i]:
            level=i
            while level < k+1:
                ans.append(c)
                level+=1
        # my_dict[i]
        # level=i
        # idx=0
        # for j in range((k+1)-i):
        #     # print(i,j)
        #     idx=0
        #     while idx < len(my_dict[i]) :
        #         ans.append(my_dict[i][idx])
        #         idx+=1
            # print(i,j)
    print(len(ans))
    print(*ans)






{1: [1], 2: [2, 4], 3: [5]}








# course=b1,b2..bn
# levels=wish
# 1 capcity
# 2
# 3
# k+1 all course

# no_level=2 =>3
# capcity=[1 2 3]
# b=[1 2 4 2 3] i=1,2,3,4,5

# ______1__________ level1-1

# ______2___4____ level2-2

# ______5____ level3-3

# _____3_____ level4-unlimited

# 4-1=   last_level - cuurent_level = 3
# 4-2=2
# 4-3=1
# 4-4=0
# 5 2 4 2 4 1 1 1 k=3
# {1:[1]
# 2:[2 4]
# 3:[5]
# }
# {1: [1], 2: [2, 4], 3: [5]}
