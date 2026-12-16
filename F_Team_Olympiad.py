from collections import Counter,defaultdict

n=int(input())
arr=list(map(int,input().split()))

arr_c=Counter(arr)

arr_dict=defaultdict(list)
if len(arr_c) !=3:
    print(0)
else:  
    most_freq=arr_c.most_common()[-1][1]
    print(most_freq)
    for i in range(len(arr)):
        arr_dict[arr[i]].append(i+1)
    ans=set()
    for i in range(most_freq):
        row=[]
        for j in range(1,4):
            row.append(arr_dict[j][i])
        print(*row)
        

