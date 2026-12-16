for _ in range(int(input())):
    n=int(input())
    arr=[int(x) for x in input().split()]
    even=[]
    odd = []
    o,e=0,0
    for i in arr:
        if i%2 == 0:
            even.append(i)
            e += 1
        else:
            odd.append(i)
            o += 1
    if e%2 == 0 and o%2 == 0:
        print("YES")
        continue
    even.sort()
    odd.sort()
    k=set(odd)
    for i in even:
        if i-1 in odd or i+1 in odd:
            print("YES")
            break
            
    else:
        print("NO")

