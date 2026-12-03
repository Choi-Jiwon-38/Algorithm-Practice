def solution(m, n, puddles):
    maps = [[None for _ in range(m)] for __ in range(n)]
    
    # 집 위치 초기화
    maps[0][0] = 1
    
    # 집 기준 x축 초기화
    for x in range(1, m):
        flag = False
        
        for px, py in puddles:
            if px - 1 == x and py - 1 == 0:
                maps[0][x] = 0
                flag = True
                break
                
        if flag:
            break
        else:
            maps[0][x] = 1
        
    # 집 기준 y축 초기화
    for y in range(1, n):
        flag = False
        
        for px, py in puddles:
            if px - 1 == 0 and py - 1 == y:
                maps[y][0] = 0
                flag = True
                break
                
        if flag:
            break
        else:
            maps[y][0] = 1
    
    for x, y in puddles:
        maps[y - 1][x - 1] = 0
        
    
    for y in range(1, n):
        for x in range(1, m):
            if maps[y][x] is not None:
                continue
            
            left = 0 if maps[y][x - 1] is None else maps[y][x - 1]
            up = 0 if maps[y - 1][x] is None else maps[y - 1][x]
            maps[y][x] = (left + up) % 1000000007
            
        
    return maps[n - 1][m - 1]