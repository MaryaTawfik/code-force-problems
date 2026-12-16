from collections import defaultdict
import math
for _ in range(int(input())):
    n=int(input())
    s=[int(x) for x in input().split()]

    mydict=defaultdict(list)
    ans=[]
    for i in range(n):
        mydict[s[i]].append(i+1)
    # print(mydict)
    possible=True
    for i in mydict.keys():
        if len(mydict[i]) <2:
            possible =False
            break
        ans.append(mydict[i][-1])
        ans.extend(mydict[i][:-1])
        
       
    print(*ans) if possible else print(-1)



# ar= non decreasing
# conditions
# 1  no student gets their own shoes
# 2  greater than or equal to their size.
#  1 2 3 {1:1,2:1,3:1}
#  1 1 1 1 1
#  1 2 3 4 5   1 1 1 2 2 2 => {1:[1,2,3],2:[4,5,6]} 3 1 2  6 4 5
#  1 2 3= 3 
#=>5 1 2 3 4

# for _ in range(int(input())):
#     n = int(input())
#     arr=list(map(int,input().split()))