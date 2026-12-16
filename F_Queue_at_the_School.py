n,t=map(int,input().split())
arr=list(input())
ans=[i for i in arr]
# print(ans)
l,r=0,1
t_=0

count=0
while t!=t_ and l<=r and r<len(arr):
    p1,p2=0,1
    while p1<(len(arr)-1)  :
        if ans[p1] == "B" and ans[p1+1] =="G":
            ans[p1]="G"
            ans[p1+1]="B"
            p1+=2
            
            
        else:
            p1+=1
            
    t_+=1
    l+=1
    r+=1


        
    
print("".join(ans))