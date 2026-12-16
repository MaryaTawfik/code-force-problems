n,k=map(int,input().split())
arr=[int(x) for x in input().split()]
# a="".join(arr)
# print(a)
target=arr[k-1]
counter=0

for i in range(n):
    if arr[i]>=target and arr[i]>0:
        counter+=1
print(counter)

# if int(a[k-1]) >0:
#     idx=a.rfind(a[k-1])
#     print(idx)
# else:
#     print(0)
# print(kthparticipant)
# lastplace=a.rfind(a[k-1])
# if lastplace != -1 :
#     print(lastplace)
# else:
#     print(0)