def solution(cap, n, deliveries, pickups):
    answer = 0

    need_d = sum(deliveries)
    need_p = sum(pickups)
    
    d_last_idx = n - 1
    p_last_idx = n - 1
    
    while need_d or need_p:
        d_slot = cap
        p_slot = cap
        
        if need_d:
            for i in range(d_last_idx, -1, -1):
                if deliveries[i] != 0:
                    d_last_idx = i
                    break
        else:
            d_last_idx = -1        
             
        if need_p:
            for i in range(p_last_idx, -1, -1):
                if  pickups[i] != 0:
                    p_last_idx = i
                    break
        else:
            p_last_idx = -1        
                

        if need_d:
            for i in range(d_last_idx, - 1, - 1):
                if not d_slot or not need_d:
                    break
                
                if deliveries[i] > 0:
                    if d_slot >= deliveries[i]:
                        d_slot -= deliveries[i]
                        need_d -= deliveries[i]
                        deliveries[i] = 0
                    else:
                        deliveries[i] -= d_slot
                        need_d -= d_slot
                        d_slot = 0

        
        if need_p:
            for i in range(p_last_idx, - 1, - 1):
                if not p_slot or not need_p:
                    break
                
                if pickups[i] > 0:
                    if p_slot >= pickups[i]:
                        p_slot -= pickups[i]
                        need_p -= pickups[i]
                        pickups[i] = 0
                    else:
                        pickups[i] -= p_slot
                        need_p -= p_slot
                        p_slot = 0
        
        last_idx = max(d_last_idx, p_last_idx)
        answer += (last_idx + 1) * 2
        
    return answer