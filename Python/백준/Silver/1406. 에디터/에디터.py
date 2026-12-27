import sys
import random
input = sys.stdin.readline

def solve():
    pass

from collections import deque
def main():
    S = list(input().strip())
    M = int(input().strip())

    left = deque(S)
    right = deque()

    for _ in range(M):
        q = list(input().strip().split())

        if q[0] == 'L' and left:
            right.appendleft(left.pop())

        if q[0] == 'D' and right:
            left.append(right.popleft())

        if q[0] == 'B' and left:
            left.pop()

        if q[0] == 'P':
            left.append(q[1])

    ans = ''
    while left:
        ans += left.popleft()

    while right:
        ans += right.popleft()

    print(ans)
    
if __name__ == '__main__':
    main()

'''
L: 왼쪽
D:  오른쪽
B: 삭제
P: 왼쪽에 추가


'''