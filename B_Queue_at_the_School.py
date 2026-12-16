# n, t = map(int, input().split())
# s = list(input())

# for _ in range(t):
#     i=0
#     while i<n-1:
#         if s[i]=='B' and s[i+1]=="G":
#             s[i], s[i+1] = s[i+1], s[i]
#             i=+2
#         else:
#             i+=1















# BGGBGG
# ['B','G','G','G','B','G','G']
 
n,t=map(int,input().split())
arr=list(input())
for _ in range(t):
    i=0
    while i < n-1:
        if arr[i]=='B' and arr[i+1]=='G':
            arr[i],arr[i+1]= arr[i+1],arr[i]
            i+=2
        else:
            i+=1
print("".join(arr))


