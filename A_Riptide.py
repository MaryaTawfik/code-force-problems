for _ in range(int(input())):
    arr=list(map(int,input().split()))
    arr.sort()
    a,b,c=arr

               
    if a == b or a == c or b==c:
        print(0)
    else:
        print( min(c-b,b-a))
        