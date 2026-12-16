from collections import defaultdict
n=int(input())
my_dict=defaultdict(int)
arr=[]
for _ in range(n):
    s=input()
    # my_dict[s]
    arr.append(s)
# print(arr)
for i in arr:
    if i not in my_dict:
        print("OK")
        my_dict[i]+=1
    else:
        ans=i + str(my_dict[i])
        print(ans)
        my_dict[i]+=1
    
