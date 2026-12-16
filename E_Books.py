n,t=map(int,input().split())
arr=[int(x) for x in input().split()]
left=0
max_=0
sum_=0
for right in range(n):
    sum_ += arr[right]
    if sum_ > t:
        while left <=right and sum_ > t :
            sum_ -= arr[left]
            left+=1
    size=(right-left)+1
    max_=max(max_,size)
print(max_)
