for _ in range(int(input())):
    n=int(input())
    s=input()
    open=0
    close=0
    for i in s:
        if i == "(" :
            open += 1
        elif i == ")" and open == 0:
            close += 1
        elif i == ")" and open != 0:
            open -= 1
    print(open)

