#sliding window
def sliding_window(arr,k):
    win_sum=0
    for i in range(k):
        win_sum+=arr[i]
    max_sum=win_sum
    for i in range(k,len(arr)):
        win_sum=win_sum-arr[i-k]+arr[i]
        if win_sum>max_sum:
            max_sum=win_sum
    return max_sum
arr=list(map(int,input().split()))
k=int(input())
print(sliding_window(arr,k))

#variable sliding window
def var_sli_win(arr,k):
    win_sum=0
    left=0
    min_len=float('inf')
    for right in range(len(arr)):
        win_sum+=arr[right]
        while win_sum>=k:
            min_len=min(min_len,right-left+1)
            win_sum-=arr[left]
            left+=1
    if min_len==float('inf'):
        return 0
    else:
        return min_len

