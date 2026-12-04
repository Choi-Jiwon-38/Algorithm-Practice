def solution(gems):
    answer = [1, len(gems)]
    
    gem_set = set(gems)
    total = len(gem_set)
    
    print(gem_set)
    
    i = 0
    j = 0
    
    gem_dict = dict()
    gem_dict[gems[0]] = 1
    
    while i <= j:
        if len(gem_dict) == total and j - i < answer[1] - answer[0]:
            answer = [i + 1, j + 1]
        
        if len(gem_dict) < total:
            if j < len(gems) - 1:
                j += 1
                if gems[j] in gem_dict:
                    gem_dict[gems[j]] += 1
                else:
                    gem_dict[gems[j]] = 1
            else:
                break    
        else:
            gem_dict[gems[i]] -= 1
            
            if gem_dict[gems[i]] == 0:
                gem_dict.pop(gems[i])
            
            i+= 1
    
    

    return answer