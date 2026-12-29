import sys
import random
input = sys.stdin.readline

from collections import deque

def solve():
    pass

def main():
    # 1 <= N <= 1,000,000
    N = int(input().strip())

    stack = []
    dq = deque()

    for _ in range(N):
        q = list(input().strip().split())

        if q[0] == '1': # 뒤에 추가
            dq.append(q[1])
            stack.append(1)

        elif q[0] == '2': # 앞에 추가
            dq.appendleft(q[1])
            stack.append(2)

        else: # 가장 마지막에 추가된 블록 제거
            if stack:
                if stack[-1] == 1:
                    dq.pop()
                else:
                    dq.popleft()

                stack.pop()

    if len(dq) == 0:
        print(0)
    else:
        print(''.join(dq))
        

if __name__ == '__main__':
    main()

'''

'''