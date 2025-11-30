def kadane(a):
    n=len(a)
    max_ending_here=0
    max_so_far = 0
    for i in range(0,n):
        max_ending_here=max_ending_here+a[i]
        if(max_ending_here<0):
            max_ending_here=0
        if(max_so_far < max_ending_here):
            max_so_far=max_ending_here
        return max_so_far
def maxcircularsum(a):
    n=len(a)
    max_kadane = kadane(a)
    max_wrap =0
    for i in range(0,n):
        max_wrap += a[i]
        a[i] = -a[i]
    max_wrap = max_wrap + kadane(a)
    if max_wrap > max_kadane:
        return max_wrap
a=[11,10,-12,5,-3,8,9,-13,10]
print("maximum ciruclar sum is ",maxcircularsum(a))


