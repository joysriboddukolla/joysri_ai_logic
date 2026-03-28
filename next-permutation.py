def fun(n):     #[1,2,3]
    i = len(n)-2 # i=1 
    while(i>=0 and n[i]>n[i+1]):
        i = i-1
    if(i>=0):
        j =  len(n)-1
        while(n[j]<n[i]):
            j = j-1
        n[i], n[j]= n[j], n[i]
    l = i+1
    r = len(n)-1
    
    while l<r:
        n[l], n[r]= n[r], n[l]
        l = l+1
        r = r-1
    return n

n1 = [1,2,3,4]
n2 = [3,2,1]

print(fun(n1))
print(fun(n2))