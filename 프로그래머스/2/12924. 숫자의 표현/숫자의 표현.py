def solution(n):
    arr = [i + 1 for i in range(n)]
    answer = 0
    
    s = 0
    e = 0
    
    total = arr[0]
    
    while s < n and e < n:
        if total == n:
            answer += 1
            
            if e < n - 1:
                e += 1
                total += arr[e]
            else:
                total -= arr[s]
                s += 1
                
        elif total < n:
            e += 1
            total += arr[e]
        else:
            total -= arr[s]
            s += 1
                
                

    return answer