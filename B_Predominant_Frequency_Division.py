for _ in range(int(input())):
    n=int(input())
    arr=[int(x) for x in input().split()]
    turn=1
    left,right=0,0
    ones,twos,threes=0,0,0
    while left <= right and right<n:
        if turn == 1:
            # if ones >= twos + threes:
            #     turn=2
            #     right +=1
            #     left=right
            #     ones,twos,threes=0,0,0
            # else:
            if arr[right] == 1:
                ones +=1

            elif arr[right] == 2:
                twos +=1
            else:
                threes +=1
            right +=1
            if right <n and ones >= twos + threes:
                turn=2
                # right +=1
                left=right
                ones,twos,threes=0,0,0
        if turn == 2:
            # if ones + twos >= threes:
            #     turn=3
            #     right +=1
            #     left=right
            #     break

            # else:
            if arr[right] == 1:
                ones +=1
        
            elif arr[right] == 2:
                twos +=1
            else:
                threes +=1
            right +=1

            if  right < n and ones + twos >= threes:
                turn=3
                # right +=1
                left=right
                break
            
    if turn == 3 and right < n:
        print("YES")
    else:
        print("NO")
        
