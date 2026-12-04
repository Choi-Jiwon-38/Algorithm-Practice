from itertools import combinations

def solution(info, query):
    answer = []
    users = dict()
    
    # dict에 모든 경우의 수 정리
    for i in info:
        i_list = list(i.split(" "))
        score = int(i_list.pop())
        
        for dash_count in range(5):
            for idxs in combinations([0, 1, 2, 3], dash_count):
            
                copy_list = i_list[:]

                for idx in idxs:
                    copy_list[idx] = '-'
                
                new_key = ''.join(copy_list)
                
                if new_key in users:
                    users[new_key].append(score)
                else:
                    users[new_key] = [score]
                
            
    for key in users.keys():
        users[key].sort()
    
    
    for q in query:
        needs = list(filter(lambda x: x != 'and', q.split(" ")))
        base_score = int(needs.pop())
        
        key = ''.join(needs)
        
        if key not in users:
            answer.append(0)
            continue
        
        scores = users[key]
        
        s = 0
        e = len(scores) - 1
        
        while s <= e:
            m = (s + e) // 2
            
            if scores[m] >= base_score:
                e = m - 1
            else:
                s = m + 1
        
#         print(s)
        
#         print(base_score, scores[s])
        
#         print(scores)
        
        answer.append(len(scores) - s)
    
    return answer