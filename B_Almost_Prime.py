def solve():
    n=int(input())
    def is_prime(x):
        d=2
        while d*d <= x:
            if x%d ==0:
                return False
            d+=1
        return True
    def is_almost_prim(x):
        count=0
    # count=0
        for i in range(2,x+1):
            if is_prime(i):
                if x%i == 0:
                    count += 1
        if count ==2:
            return True
        return False
    counts =0
    for i in range(1,n+1):
        if is_almost_prim(i):
            counts += 1
    print(counts)
solve()