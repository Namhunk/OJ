import sys
import random
input = sys.stdin.readline

def solve():
    pass

def main():
    # 1 <= N <= 1e6
    N = int(input().strip())

    ans = 0 # 과제를 수행하고 난 뒤 점수
    stack = []
    for _ in range(N):
        # 1 <= A <= 100, 1 <= T <= 1e6
        hw = list(map(int, input().strip().split()))

        if hw[0] == 0:
            if stack:
                stack[-1][-1] -= 1
        else:
            stack.append([hw[1], hw[2]-1])

        if stack and stack[-1][-1] == 0:
            A, T = stack.pop()
            ans += A

    print(ans)

if __name__ == '__main__':
    main()

'''
1. 과제는 가장 최근에 나온 순서대로 한다. 또한 과제를 받으면 바로 시작한다.

2. 과제를 하던 도중 새로운 과제가 나온다면, 하던 과제를 중단하고 새로운 과제를 진행한다.

3. 새로운 과제가 끝났다면, 이전에 하던 과제를 이전에 하던 부분부터 이어서 한다.
    (성애는 기억력이 좋기 때문에 아무리 긴 시간이 지나도 본인이 하던 부분을 기억할 수 있다.)

    
---------------------------------------------------------------------------
1. stack 사용
2. 최근 받은 과제를 먼저 수행
3. 과제를 받으면 T-1 수행

'''