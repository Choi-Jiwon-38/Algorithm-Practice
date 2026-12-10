def solution(name):
    answer = 0
    n = len(name)
    
    for c in name:
        answer += min(ord(c) - ord('A'), ord('Z') - ord(c) + 1)
    
    # 모두 순차적으로 접근하는 것이 가장 길다
    dist = n - 1
    
    for i in range(n):
        j = i + 1

        while j < n and name[j] == 'A':
            j += 1
            
            # 1. i까지 갔다가 j로 돌아감
            dist1 = (n - j) + i * 2 
            
            # 2. j까지 갔다가 i로 돌아감
            dist2 = (n - j) * 2 + i
            
            dist = min(dist, dist1, dist2)
            
    answer += dist
            
    
    return answer