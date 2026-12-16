#  1 4 5 3 2 1
#   2 4 5 3 2 
#    3 4 5 3
#     4 5 4

t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    left,right=0,n-1
    for i in range(1,n) :
        if i == arr[left]:
            left+=1
        elif i == arr[right]:
            right-=1

        else:
            print("NO")
            break
    else:
        print("YES")


   



