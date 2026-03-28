def fun(s):
    visited_set = set()
    l = 0
    maximum = 0
    for i in range(len(s)):
        while(s[i] in visited_set):
            visited_set.remove(s[i])
            l=l+1
        visited_set.add(s[i])
        maximum = max(maximum, i-l+1)
    return maximum

s1 = "abcabcbb"
s2 = "bbbbb"
print(fun(s1))
print(fun(s2))