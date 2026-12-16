for _ in range(int(input())):
    n=int(input())
    mat=[]
    for _ in range(n):
        row=list(input())
        mat.append(row)
    count=0
    for i in range(n//2):
        # zeros=0
        # ones=0
        for j in range((n+1)//2):
            v1=int(mat[i][j])
            v2=int(mat[j][n-1-i])
            v3=int(mat[n-1-i][n-1-j])
            v4=int(mat[n-1-j][i])
            ones = v1+v2+v3+v4
            zeros = 4-ones
            count += min(ones,zeros)

    #         zeros=0
    #         ones=0
    #         if mat[i][j] != mat[j][n-1-i] != mat[n-1-i][n-1-j] != mat[n-1-j][i]:
    #             if mat[i][j] == "0":
    #                 zeros +=1
    #             else:
    #                 ones += 1
    #             if mat[j][n-1-i] == "0":
    #                 zeros +=1
    #             else:
    #                 ones += 1
    #             if mat[n-1-i][n-1-j] == "0":
    #                 zeros += 1
    #             else:
    #                 ones += 1
    #             if mat[n-1-j][i] == "0":
    #                 zeros += 1
    #             else:
    #                 ones += 1
    #         count += min(ones,zeros)
    print(count)
        
                



                
