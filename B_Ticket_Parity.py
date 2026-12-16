def iseven(a):
    if a%2 == 0:
        return True
def isodd(a):
    if a%2 == 1:
        return True


for _ in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    odd=0
    even=0
    for i in range (n):
        if (iseven(i) and isodd(arr[i])) or (iseven(arr[i]) and isodd(i)):
            if iseven(i):
                even += 1
            if isodd(i):
                odd += 1

    if odd == even :
        print(odd)
    else:
        print(-1)