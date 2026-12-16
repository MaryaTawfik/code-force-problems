from collections import Counter
n=int(input())
s=input()
arr=[]
p=0
while p<(len(s)-1):
    row=[]
    row.append(s[p])
    row.append(s[p+1])
    arr.append("".join(row))
    p+=1
print(arr)
arr_=Counter(arr)
most=arr_.most_common(1)[0][0]
print(most)