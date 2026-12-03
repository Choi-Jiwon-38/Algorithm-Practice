from itertools import combinations

def solution(orders, course):
    answers = []
    combi_dict = dict()

    max_by_length = [[0, []] for _ in range(10)]
    
    for order in orders:
        order = sorted(order)
        for length in course:
            for c in combinations(order, length):
                r = ''.join(c)
                if r in combi_dict:
                    combi_dict[r] += 1
                else:
                    combi_dict[r] = 1
    
    for key, value in combi_dict.items():
        if max_by_length[len(key) - 1][0] < value and value > 1:
            max_by_length[len(key) - 1][0] = value
            max_by_length[len(key) - 1][1] = [key]
        elif max_by_length[len(key) - 1][0] == value:
            max_by_length[len(key) - 1][1].append(key)
        else:
            continue
    
    for c in course:
        for answer in max_by_length[c - 1][1]:
            answers.append(answer)
    
    answers.sort()
    
    return answers