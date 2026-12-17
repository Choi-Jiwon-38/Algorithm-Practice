def solution(n):
    next_num = n + 1
    
    while True:
        if bin(next_num)[2:].count('1') == bin(n)[2:].count('1'):
            return next_num
            break
        
        next_num += 1
    
    