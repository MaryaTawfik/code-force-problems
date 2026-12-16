# for _ in range(int(input())):
#     n=int(input())
#     arr=[int(x) for x in input().split()]
#     found=False
#     for j in range(1,n-1):
#         if arr[j-1] < arr[j] and arr[j+1]<arr[j]:
#             found=True
#             print("YES")
#             print(j,j+1,j+2)
#             break
        
#     if not found:
#         print("NO")















for _ in range(int(input())):
    n=int(input())
    arr=[int(x) for x in input().split()]
    for j in range(1,n-1):
        if arr[j-1]<arr[j] and arr[j+1]<arr[j]:
            print("YES")
            print(j-1+1,j+1,j+1+1)
            break
    else:
        print("NO")
 