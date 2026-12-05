from collections import deque

def solution(plans):
    answer = []
    
    plans.sort(key=lambda x: x[1])

    q = deque([])
    paused = []
    
    for name, start, playtime in plans:
        h, m  = map(int, start.split(":"))
        q.append([name, h * 60 + m, int(playtime)])
    
    curr = q.popleft()
    time = curr[1]
    
    while q:    
        if time + curr[2] >= q[0][1]:
            # 현재 과제를 딱 끝낸 경우
            if time + curr[2] == q[0][1]:
                answer.append(curr[0])
            else: # 현재 과제를 못 끝내는 경우
                paused.append([curr[0], q[0][1], curr[2] - (q[0][1] - time)])
                
            curr = q.popleft()
            time = curr[1]
        else:
            # 현재 과제를 다 끝낸 경우
            answer.append(curr[0])
            
            if paused:
                time = time + curr[2]
                curr = paused.pop()
            else:
                curr = q.popleft()
                time = curr[1]
    
    if curr:
        answer.append(curr[0])
        
    while paused:
        answer.append(paused.pop()[0])
    
    
    return answer