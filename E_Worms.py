from bisect import bisect_left


n=int(input())
arr = list(map(int,input().split()))
m=int(input())
q=list(map(int,input().split()))
x=[0 for x in range(n)]
for i in range(len(arr)):
    x[i]=x[i-1]+arr[i]
# print(x)
bisect_left(x,1)
for i in q:
    print(bisect_left(x,i)+1)

