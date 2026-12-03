def solution(n, times):
    s = 1
    e = min(times) * n
    
    while s <= e:
        m = (s + e) // 2
        count = 0
        
        for time in times:
            count += m // time
    
        if count >= n:
            e = m - 1
        else:
            s = m + 1
        
    
    return s