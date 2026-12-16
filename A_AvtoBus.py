for _ in range(int(input())):
    n=int(input())
    if n < 4 or n%2 ==1:
        print(-1)
        continue
    zmax=0
    zmin=0 
    # for max
    if n%6 == 0 :
        zmin=n//6
    else:
        zmin = n//6 + 1
    # for min
    
    zmax = n//4
    print(zmin , zmax)

     
