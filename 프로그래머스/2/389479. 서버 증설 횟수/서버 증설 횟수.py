from collections import deque

def solution(players, m, k):
    answer = 0
    server = deque([])
    server_count = 0
    
    for time in range(24):
        # 서버 반납 시간이 된 경우
        if server and time == server[0][0]:
            server_count -= server[0][1]
            server.popleft()
        
        required_server_count = players[time] // m
        
        need_server_count = required_server_count - server_count
        
        if need_server_count <= 0:
            continue
        else:
            answer += need_server_count
            server_count += need_server_count
            server.append([time + k, need_server_count])
        
    
    
    return answer