def solution(board, skill):
    answer = 0
    n = len(board)
    m = len(board[0])
    
    prefix_sum = [[0 for __ in range(m)] for _ in range(n)]
    
    # 누적합 배열 초기화
    for type, r1, c1, r2, c2, degree in skill:
        if type == 1:
            degree *= -1
        
        prefix_sum[r1][c1] += degree
        
        if r2 + 1 < n:
            prefix_sum[r2 + 1][c1] += -degree
        if c2 + 1 < m:
            prefix_sum[r1][c2 + 1] += -degree
        if r2 + 1 < n and c2 + 1 < m:
            prefix_sum[r2 + 1][c2 + 1] += degree
    
    
    # 가로합 계산
    for i in range(n):
        for j in range(1, m):
            prefix_sum[i][j] += prefix_sum[i][j - 1]
    
    # 세로합 계산
    for i in range(m):
        for j in range(1, n):
            prefix_sum[j][i] += prefix_sum[j - 1][i]
    
    # 전체 상황 한 번에 계산
    for i in range(n):
        for j in range(m):
            board[i][j] += prefix_sum[i][j]
            
            if board[i][j] > 0:
                answer += 1
        
    return answer