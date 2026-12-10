import sys
input = sys.stdin.readline

n, m = map(int, input().split(" "))
trees = list(map(int, input().split(" ")))


i = 0
j = 2000000001

answer = 0

while i <= j:
    h = (i + j) // 2
    get = 0
    
    for tree in trees:
        get += max(0, tree - h)


    if get < m: # 아직 모자른 경우
        j = h - 1
    else:
        answer = max(answer, h)
        i = h + 1

print(answer)