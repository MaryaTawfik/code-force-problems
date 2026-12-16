t,n= map(int,input().split())

def ask(x):
    if x == n-1:
        return 1
    behind=ask(x+1)
    person=behind+1
    return person
ask(1)


1 2 3 4 