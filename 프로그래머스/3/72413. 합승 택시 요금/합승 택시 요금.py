import heapq

def dijkstra(n, start, graph):
    dist = [float('inf') for _ in range(n + 1)]
    dist[start] = 0
    
    pq = [(0, start)]
    
    while pq:
        curr_fee, curr_node = heapq.heappop(pq)
        
        # 이미 더 최단 거리로 갱신되어 있는 경우
        if dist[curr_node] < curr_fee:
            continue
        
        for next_node, fee in graph[curr_node]:
            if curr_fee + fee > dist[next_node]:
                continue
            
            dist[next_node] = curr_fee + fee
            heapq.heappush(pq, [curr_fee + fee, next_node])
    
    return dist
        


def solution(n, s, a, b, fares):
    answer = float('inf')
    graph = [[] for _ in range(n + 1)]
    
    for c, d, f in fares:
          graph[c].append([d, f])
          graph[d].append([c, f])
    
    distS = dijkstra(n, s, graph)
    distA = dijkstra(n, a, graph)
    distB = dijkstra(n, b, graph)
    
    for i in range(1, n + 1):
        answer = min(answer, distS[i] + distA[i] + distB[i])
    
    return answer