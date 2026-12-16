for _ in range(int(input())):
    q,d=map(int,input().split())
    arr=list(map(int,input().split()))
    
    for i in arr:
        flag = False
        k=str(i)
        if str(d) in k or d*10 <= i:
            print("YES")
            flag=True
            
        else:
            ind = i
            while ind >=0:
                ind -= d
                k=str(ind)
                if str(d) in k:
                    print("YES")
                    flag=True
                    break
        if not flag:
            print("NO")


        