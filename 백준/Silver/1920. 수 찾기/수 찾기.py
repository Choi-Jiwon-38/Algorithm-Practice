import sys
input = sys.stdin.readline


n = int(input())
a = list(map(int, input().split(" ")))

a.sort()

m = int(input())
targets = list(map(int, input().split(" ")))

for target in targets:
    s = 0
    e = n - 1

    found = False

    while not found and s <= e:
        m = (s + e) // 2

        if a[m] == target:
            found = True
            break

        if target < a[m]:
            e = m - 1
        elif target > a[m]:
            s = m + 1

    print(1 if found else 0)