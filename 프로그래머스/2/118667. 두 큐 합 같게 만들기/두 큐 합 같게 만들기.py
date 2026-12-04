from collections import deque

def solution(queue1, queue2):
    answer = -1
    s1 = sum(queue1)
    s2 = sum(queue2)
    
    queue1 = deque(queue1)
    queue2 = deque(queue2)
    
    count = 0
    
    while count < (len(queue1) + len(queue2)) * 2:
        if s1 == s2:
            answer = count
            break
            
        if s1 < s2:
            queue1.append(queue2.popleft())
            s1 += queue1[-1]
            s2 -= queue1[-1]
        else:
            queue2.append(queue1.popleft())
            s2 += queue2[-1]
            s1 -= queue2[-1]

        count += 1

        
    return answer