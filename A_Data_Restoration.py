n= int(input())
x = list(map(int,input().split()))
y = sorted(x)
# print(x)
# print(y)
i=0
j=n-1
a,b=-1,-1
isfind=False
if x == y:
    print(0)
else:
    while i <= j:
        if a == -1:
            if x[i] != y[i]:
                a=i
            else:
                i+=1
        if b == -1:
            if x[j] != y[j]:
                b=j
            else:
                j -= 1
        if a != -1 and b != -1:
            isfind = True
            # print(a+1 , b+1)
            break
# print(a,b)
# print(x[::a],y[a:b+1])
    if isfind and x[a:b+1][::-1] == y[a:b+1]:
        print(a+1,b+1)
    else:
        print(-1)
