def solution(n, times):
    i = min(times)
    j = i * n
    
    answer = j
    
    while i <= j:
        m = (i + j) // 2
        
        p = sum(m // time for time in times)
    
        if p < n:
            i = m + 1
        else:
            answer = min(answer, m)
            j = m - 1
    
    return answer