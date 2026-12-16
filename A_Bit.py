n=int(input())
op=0
for _ in range(n):
    s=set(input())
    # op=0
    for i in s:
        if i == '+':
            op+=1
        elif i == '-':
            op-=1
print(op)