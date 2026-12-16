
#       1 2 3 4 5
#    1 [[0,0,0,0,0]
#    2 [0,0,0,0,1]
#    3 [0,0,0,0,0]
#    4 [0,0,0,0,0]
#    5 [0,0,0,0,0]]
# print(mat[1][1])

mat=[]
# print(mat[1][1])
for _ in range(5):
    row=list(map(int,input().split()))
    mat.append(row)

flag=False
for i in range(5):
    for j in range(5):
        if mat[i][j]==1:
            movr=abs(2-i)
            movc=abs(2-j)
            res=movr+movc
            print(res)
            flag=True
    if flag == True :
        break
    
        

