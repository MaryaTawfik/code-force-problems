n,d=map(int,input().split())
powers=list(map(int,input().split()))
powers.sort()
wins=0
remaining=n
r=n-1
while remaining > 0:
    needed = (d//powers[r])+1
    if remaining >=needed:
        wins += 1
        remaining -= needed
        r -= 1
    else:
        break
print(wins)