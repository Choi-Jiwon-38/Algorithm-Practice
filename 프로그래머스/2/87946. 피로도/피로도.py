answer = 0

def go_to_dungeons(n, k, dungeons, visited):
    global answer
    
    answer = max(answer, visited.count(True))
    
    for i in range(n):
        if not visited[i] and k >= dungeons[i][0]:
            visited[i] = True
            go_to_dungeons(n, k - dungeons[i][1], dungeons, visited)
            visited[i] = False

def solution(k, dungeons):
    n = len(dungeons)
    visited = [False for _ in range(n)]
    go_to_dungeons(n, k, dungeons, visited)
    
    return answer