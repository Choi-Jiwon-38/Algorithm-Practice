def solution(N, number):
    if N == number:
        return 1
    
    num_dict = dict()
    
    for i in range(1, 9):
        num_dict[i] = set()
        num_dict[i].add(int(str(N) * i))

        
    for i in range(2, 9):
        for j in range(1, i):
            
            for num1 in num_dict[j]:
                for num2 in num_dict[i - j]:
                    num_dict[i].add(num1 + num2)
                    
                    if num1 - num2 > 0:
                        num_dict[i].add(num1 - num2)
                    
                    if num1 > 0 and num2 > 0:
                        num_dict[i].add(num1 * num2)
                        if num1 // num2 > 0:
                            num_dict[i].add(num1 // num2)

        if number in num_dict[i]:
            return i 

    return -1