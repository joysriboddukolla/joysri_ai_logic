from typing import List

def fun(n):
    l = 0 # start index
    r = len(n)-1 # which would be last index
    
    while(l<r):
        middle = l+(r-l)//2   #[1,2,3,4] ==> [0,1,2,3]
        
        if(n[middle]>n[r]):
            l = middle+1
        else:
            r = middle #now it became half
    return n[l]

n = [3,4,5,1,2]
n2 = [4,5,6,7,0,1,2]
print(fun(n))
print(fun(n2))
        