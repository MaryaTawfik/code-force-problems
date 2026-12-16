from collections import Counter
g=input()
r=input()
new=g+r
pile=input()
counter_n=Counter(new)
counter_p=Counter(pile)

if len(new) != len(pile):
    print ("NO")
else:
    for i in counter_n.keys():
        if  i not in counter_p or counter_n[i] != counter_p[i]:
            # print(i)
            print("NO")
            break
    else:
        print("YES")

