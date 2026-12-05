def ban(user_id, banned_id, used, answers, curr = '', step = 0):
    if step == len(banned_id):
        answers.add(''.join(sorted(list(curr))))
        return

    
    target_id = banned_id[step]
    
    for i in range(len(user_id)):
        if used[i]:
            continue
        
        if len(user_id[i]) != len(target_id):
            continue
        
        flag = True
        for j in range(len(target_id)):
            if target_id[j] == '*':
                continue
            
            if user_id[i][j] != target_id[j]:
                flag = False
                break
        
        if flag:
            used[i] = True
            ban(user_id, banned_id, used, answers, curr + str(i), step + 1)
            used[i] = False
    

def solution(user_id, banned_id):
    used = [False for _ in range(len(user_id))]
    answers = set()
    
    ban(user_id, banned_id, used, answers)
    
    return len(answers)