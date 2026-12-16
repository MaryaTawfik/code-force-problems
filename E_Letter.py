from collections import Counter
s=input()
needed=input()
s_=Counter(s)
needed_=Counter(needed)
# print(s_)
# print(needed_)
for i in needed:
    if i == " ":
        continue
    if i in s_ :
        if needed_[i] > s_[i]:
            print("NO")
            break
    else:
        print("NO")
        break
else :
    print("YES")
