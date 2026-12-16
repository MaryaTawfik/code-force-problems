for  _ in range(int(input())):
    n=int(input())
    lst= list(input())
    if n == 1:
        print(2)
        continue
    left , right =0,1
    zmax = 0 
    while left <= right and right < n:
        while right < n and lst[left] == lst[right] :
            right += 1
        window = right - left + 1
        zmax = max(zmax , window)
        left += 1
    print(zmax)
        
    #     if lst[left] == lst[right]:
    #         right += 1
    #     else:
    #         window = right - left
    #         zmax = max(zmax,window)
    #         left = right 
    #         right+1
    # print(zmax+1)