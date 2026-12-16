









# target=5

# 4 2 2 7 x and y x-y=k x-k=y
# 4 -> 4-2 -> 4-2 - (2-2)=4-2 
# 2 -> 2-2
# 7->7-2 -> 7-2 - (2-2)=5 -> 7-2 -(4-2)=7-4=3

for _ in range(int(input())):
    n,k=map(int,input().split())
    arr=list(map(int,input().split()))
    arr1=set(arr)
    for i in arr:
        if i-k in arr1:
            print("YES")
            break
    else:
        print("NO")


#lets say our arr =[2,3,4] and we want to make the 3rd element alon 
# a1=2 so we eliminate first then our arr =[a2-a1,a3-a1]
# then we eliminatr a2  where a2=a2-a1   arr =[a3-a1 - a2] => a3-a1 -(a2-a1) => a3 - a1 - a2 +a1 =>a3-a2  so if a3-a2 == k yese we get k as the last element  and because we can choose any elements to be as the last we should check each elements








