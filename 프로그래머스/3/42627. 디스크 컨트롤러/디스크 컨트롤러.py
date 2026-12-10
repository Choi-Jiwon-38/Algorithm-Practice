import heapq
from collections import deque

def solution(jobs):
    n = len(jobs)
    answer = []
    # 작업을 요청 시간 순으로 정렬
    jobs.sort(key=lambda x: x[0])
    jobs = deque(jobs)
    
    task_q = []
    
    time = 0
    idx = 0
    
    while len(answer) < n:
        # 현재 시간 기준으로 대기 큐를 업데이트
        while jobs and time >= jobs[0][0]:
            s, l = jobs.popleft()
            heapq.heappush(task_q, [l, s, idx])
            idx += 1
            
        # 만약에 대기 큐에 작업이 있다면
        while task_q:
            l, s, idx = heapq.heappop(task_q)
            
            time += l
            answer.append(time - s)
            
            while jobs and time >= jobs[0][0]:
                s, l = jobs.popleft()
                heapq.heappush(task_q, [l, s, idx])
                idx += 1
        
        # 시간 건너기가 필요한 경우
        if jobs and time < jobs[0][0]:
            time = jobs[0][0]
            

    return sum(answer) // len(answer)