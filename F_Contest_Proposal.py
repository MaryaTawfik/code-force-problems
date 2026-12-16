# a= 800 1000 1400 1800 2000 2000  
# b=800 1200 1500 1800 2200 3000

# w  1000 1400  w    2000 2000 2200 2700

# 800 1200 1500 1800 2200 3000

target ai <= bi 0,0 1000 800 1,1 2,2

w 
p1 2000
p2 3000

for _ in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))

    p1,p2=0,0
    counter=0
    while p2 < len(b) and p1<=p2:
        if a[p1] > b[p2] :
            p2+=1
            counter+=1
        else:
            p1+=1
            p2+=1
    print(counter)
        




