def counter(s):
    count=0
    ones=0
    for i in s:
        if i == "1":
            ones+=1
        else:
            count+=ones
    return count
for _ in range(int(input())):
    n=int(input())
    s=list(input())
    print("Bob") if counter(s)%4 == 0 else print("Alice")
   
