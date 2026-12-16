def fib(n):
    if n == 1 or  n == 0:
        return 1
    return fib(n-1) + fib(n-2)
n=int(input())
fub=[]
for i in range(n+1):
    fub.append(fib(i))
ans=[]
for i in range(1,n+1):
    if i in fub:
        ans.append('O')
    else:
        ans.append('o')
print("".join(ans))