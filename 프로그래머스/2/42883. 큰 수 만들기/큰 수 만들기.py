from collections import deque

def solution(number, k):
    stack = []
    
    for i in range(len(number)):
        if not stack:
            stack.append(number[i])
        else:            
            while k and stack and stack[-1] < number[i]:
                stack.pop()
                k -= 1

            stack.append(number[i])
    
    
    answer = ''.join(stack)
    
    return answer if not k else answer[:-k]