from collections import Counter
for _ in range(int(input())):
    s=input()
    s_=Counter(s)
    ans=[]
    # for key,val in s_.items():
    #     if val%2!=0:
    #         ans.append(key)
    # ans=[]
    # p1=0
    # while p1<len(s)-1:
    #     if p1!=len(s)-1:
    #         if s[p1]!=s[p1+1]:
    #             ans.append(s[p1])
    #             p1+=1
    #         else:
    #             p1+=2
    #     else:
    #         ans.append(s[p1])
    # ans.sort()
    # print("".join(ans))
            