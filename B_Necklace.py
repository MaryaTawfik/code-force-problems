from collections import defaultdict
import sys
def solve():
    n=int(input())
    arr=[int(x) for x in input().split()]


    freq=[0]*(n+1)
    j=0
    distinict=0
    zmax=float('-inf')
    for i in range(n):
        
        if freq[arr[i]] == 0:
            distinict += 1
        freq[arr[i]] += 1



        
        # print(my_dict,my_dict.values())
        # print(len(my_dict))
        while distinict > 2 and j <= n:
            
            freq[arr[j]] -= 1
            # print(my_dict)
            if freq[arr[j]] == 0:
                distinict -= 1
                # print("++++++++++++++the deleted++++++++++++++++++++++")
                # print(my_dict)
            j += 1
        if zmax < freq[arr[i]]:
            zmax =  freq[arr[i]]

    if distinict == 1 and j == 0:
        print(0)
    else:
        print(zmax)

solve()