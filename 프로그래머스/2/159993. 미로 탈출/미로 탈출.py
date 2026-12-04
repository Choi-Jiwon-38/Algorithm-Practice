from collections import deque

def solution(maps):
    answer = 0
    s_pos = None
    l_pos = None
    e_pos = None
    
    n = len(maps)
    m = len(maps[0])
    
    
    dirs = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1)
    ]

    
    for i in range(n):
        for j in range(m):
            if maps[i][j] == 'S':
                s_pos = (i, j)
            elif maps[i][j] == 'L':
                l_pos = (i, j)
            elif maps[i][j] == 'E':
                e_pos = (i, j)
           
    # S -> L
    q = deque([[s_pos[0], s_pos[1], 0]])
    visited = [[False for _ in range(m)] for __ in range(n)]
    
    flag = False
    
    while q:
        cy, cx, cd = q.popleft()
        
        for dy, dx in dirs:
            ny = cy + dy
            nx = cx + dx
            nd = cd + 1
            
            if 0 <= ny and ny < n and 0 <= nx and nx < m and not visited[ny][nx] and maps[ny][nx] != 'X':
                visited[ny][nx] = True
                
                if ny == l_pos[0] and nx == l_pos[1]:
                    answer += nd
                    flag = True
                else:
                    q.append([ny, nx, nd])

        if flag:
            break
            
    if answer == 0:
        return -1

    # L -> E
    q = deque([[l_pos[0], l_pos[1], 0]])
    visited = [[False for _ in range(m)] for __ in range(n)]
    
    flag = False
    
    while q:
        cy, cx, cd = q.popleft()
        
        for dy, dx in dirs:
            ny = cy + dy
            nx = cx + dx
            nd = cd + 1
            
            if 0 <= ny and ny < n and 0 <= nx and nx < m and not visited[ny][nx] and maps[ny][nx] != 'X':
                visited[ny][nx] = True
                
                if ny == e_pos[0] and nx == e_pos[1]:
                    answer += nd
                    flag = True
                else:
                    q.append([ny, nx, nd])

        if flag:
            break
    
    if not flag:
        return -1
    
    
    return answer