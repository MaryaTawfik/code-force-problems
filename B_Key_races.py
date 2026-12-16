s,v1,v2,t1,t2=map(int,input().split())
resv1=(s*v1)+t1+t1
resv2=(s*v2)+t2+t2
if resv2<resv1:
    print("Second")
elif resv1<resv2:
    print("First")
else:
    print("Friendship")