import heapq

def solution(book_time):
    
    book_time.sort(key=lambda x: x[0])    

    answer = 0
    
    hotels = []
    
    for start_time, end_time in book_time:
        sh, sm = map(int, start_time.split(":"))
        eh, em = map(int, end_time.split(":"))
        
        s_time = 60 * sh + sm
        e_time = 60 * eh + em
        
        if not hotels:
            hotels.append([s_time, e_time + 10])
        else:
            flag = False
            
            for i in range(len(hotels)):
                if e_time + 10 <= hotels[i][0]: # 기존 호실 앞으로 배치할 수 있는 경우
                    hotels[i][0] = s_time
                    flag = True
                elif s_time >= hotels[i][1]:    # 기존 호실 뒤로 배치할 수 있는 경우
                    hotels[i][1] = e_time + 10
                    flag = True
                    break
            
            if not flag:
                hotels.append([s_time, e_time + 10])
    
    return len(hotels)
