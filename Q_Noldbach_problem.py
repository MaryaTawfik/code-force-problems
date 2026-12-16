n,k=map(int,input().split())
def is_prime (n):
    ans=[]
    d=2
    while d*d <=n:
        while n %d ==0 :
            ans.append(d)
            n//=d
        d += 1
    if n >1 :
        ans.append(n)
    print(ans)
is_prime(n)