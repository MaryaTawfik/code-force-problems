n=int(input())
lst=[int(x) for x in input().split()]
a,b = 0,n-1
A,B=0,0
while a<=b:
    if A <= B:
        A += lst[a]
        a += 1
    else:

        B += lst[b]
        b -= 1
print(a,n-1-b)



