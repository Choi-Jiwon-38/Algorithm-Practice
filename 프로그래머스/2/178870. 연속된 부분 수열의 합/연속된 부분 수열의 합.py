def solution(sequence, k):
    answer = [0, len(sequence) - 1]
    
    i = 0
    j = 0
    curr = sequence[0]
    
    while i <= j:
        if curr == k:
            if j - i < answer[1] - answer[0]:
                answer = [i, j]
            
        if curr > k:
            curr -= sequence[i]
            i += 1
        else:
            if j < len(sequence) - 1:
                j += 1
                curr += sequence[j]
            else:
                break
    
    return answer