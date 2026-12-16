s=input()
number=[]
i=1
n=len(s)-1
while i <=n:
    if s[i] == "-" and s[i+1]=="-":
        number.append("2")
        i+=2
    elif s[i]=="-" and s[i+1]==".":
        number.append("1")
        i+=2

    elif s[i]==".":
        number.append("0")
        i+=1

print("".join(number))