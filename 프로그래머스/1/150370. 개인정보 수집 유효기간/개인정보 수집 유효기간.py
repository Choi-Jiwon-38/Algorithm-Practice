def solution(today, terms, privacies):
    answer = []
    ty, tm, td = map(int, today.split("."))
    
    term_dict = dict()
    
    for term in terms:
        t, e = term.split(" ")
        term_dict[t] = int(e) * 28
    
    for i in range(len(privacies)):
        privacy = privacies[i]
        date, t = privacy.split(" ")
        py, pm, pd = map(int, date.split("."))
        
        pd += term_dict[t]
        
        if pd > 28:
            if pd % 28 == 0:
                pm += pd // 28 - 1
                pd = 28
            else:
                pm += pd // 28
                pd %= 28
            
            if pm > 12:
                if pm % 12 == 0:
                    py += pm // 12 - 1
                    pm = 12
                else:
                    py += pm // 12
                    pm %= 12
        
        if ty > py:
            answer.append(i + 1)
            continue
        elif ty == py:
            if tm > pm:
                answer.append(i + 1)
                continue
            elif tm == pm:
                if td >= pd:
                    answer.append(i + 1)
                    continue

    
    return answer