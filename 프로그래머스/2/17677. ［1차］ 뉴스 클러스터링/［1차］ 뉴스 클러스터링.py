def solution(str1, str2):
    # 대소문자 구별 안하므로 대문자로 통일
    str1 = str1.upper()
    str2 = str2.upper()
    
    n1 = len(str1)
    n2 = len(str2)
    
    dict1 = dict()
    dict2 = dict()
    

    for i in range(n1 - 1):
        # 영문자 외 다른 것이 들어온 경우에는 쌍 추가 X
        if str1[i] < 'A' or str1[i] > 'Z':
            continue
        
        if str1[i + 1] < 'A' or str1[i + 1] > 'Z':
            continue
        
        # 글자 쌍 추가
        word = str1[i:i+2]
        
        if word in dict1:
            dict1[word] += 1
        else:
            dict1[word] = 1

    
    for i in range(n2 - 1):
        # 영문자 외 다른 것이 들어온 경우에는 쌍 추가 X
        if str2[i] < 'A' or str2[i] > 'Z':
            continue
        
        if str2[i + 1] < 'A' or str2[i + 1] > 'Z':
            continue
        
        # 글자 쌍 추가
        word = str2[i:i+2]
        
        if word in dict2:
            dict2[word] += 1
        else:
            dict2[word] = 1
    
    used = dict()
        
    gyo = 0
    hap = 0

    for key in dict1.keys():
        used[key] = True
        
        if key in dict2:
            gyo += min(dict1[key], dict2[key])
            hap += max(dict1[key], dict2[key])
        else:       
            hap += dict1[key]
    
    for key in dict2.keys():
        if key in used:
            continue
        
        hap += dict2[key]
    
    answer = 1 if gyo == 0 and hap == 0 else gyo / hap
    
    return int(answer * 65536)