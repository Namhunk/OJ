import sys
input = sys.stdin.readline

from collections import deque
def solve():
    pass

def main():
    # 1 <= N <= 200,000
    N = int(input().strip())

    a = list(map(int, input().strip().split()))
    b = list(map(int, input().strip().split()))

    ans = 0
    start = 0
    end = 0
    add = -float('inf')

    for i in range(N):
        if b[i] == 1:
            ans += a[i]
            end -= a[i]
        else:
            end += a[i]
            
        add =  max(add, end - start)
        start = min(start, end)

    print(ans + add)

if __name__ == '__main__':
    main()

'''
i번 전구가 켜져있다면 밝기는 a[i]
N개의 전구 중 연속한 한 개 이상 선택한 후 전구의 상태를 뒤집을 수 있음
뒤집기는 무조건 한 번 수행

1. 현재 켜져있는 전구의 밝기를 구함
2. start위치 < end위치

-3 2 -5

-3, 
'''