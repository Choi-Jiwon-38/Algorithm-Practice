def solution(diffs, times, limit):
    # 최저 숙련도
    s = 1 
    # 최고 숙련도
    e = 100000    
    
    n = len(diffs)
    
  
    while s <= e:
        level = (s + e) // 2
        
        cost = 0
        
        for i in range(n): 
            diff = diffs[i]
            time_cur = times[i]

            if diff <= level:
                cost += time_cur
            else:
                cost += (diff - level) * (time_cur + times[i - 1]) + time_cur
    
        
        if cost <= limit:
            e = level - 1
        else:
            s = level + 1
    
    return s