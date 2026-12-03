def solution(fees, records):
    answer = []
    car_dict = dict()
    
    for record in records:   
        hm, car_num, type = record.split(" ")
        h, m = hm.split(":")

        time = int(h) * 60 + int(m)

        if car_num in car_dict:
            car_dict[car_num].append(time)
        else:
            car_dict[car_num] = [time]
    
    
    for key in car_dict.keys():
        if len(car_dict[key]) % 2 == 1: # 출차 기록이 없는 경우
            car_dict[key].append(23 * 60 + 59)
    
    keys = sorted(list(car_dict.keys()))
    
    for car_num in keys:
        total_time = 0
        cost = 0
        
        while car_dict[car_num]:
            end = car_dict[car_num].pop()
            start = car_dict[car_num].pop()
            total_time += end - start
        
        if total_time <= fees[0]:
            cost = fees[1]
        else:
            rest = total_time - fees[0]
            extra = rest // fees[2] if rest % fees[2] == 0 else rest // fees[2] + 1
            cost = fees[1] + extra * fees[3]
            
        answer.append(cost)
    

    return answer