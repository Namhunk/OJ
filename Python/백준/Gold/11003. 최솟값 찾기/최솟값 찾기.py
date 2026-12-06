import sys
input = sys.stdin.readline

from collections import deque
def main():
    # 1 <= L <= N <= 5,000,000
    N, L = map(int, input().strip().split())

    # -1e9 <= A[i] <= 1e9
    A = list(map(int, input().strip().split()))

    q = deque()
    D = [0]*N

    for i in range(N):
        cur = A[i]      # 현재 값

        while q and A[q[-1]] >= cur: # 새로운 값보다 크면 최솟값 불가능
            q.pop()

        q.append(i)

        while q[0] <= i - L: # D[i]는 최소 i - L + 1 부터
            q.popleft()

        D[i] = A[q[0]]

    print(*D)


if __name__ == '__main__':
    main() 

"""
N개의 수 A[1], A[2], .. A[N] 과 L이 주어짐
D[i] = A[i-L+1] ~ A[i] 중 최솟값이라 할 떄, D에 저장된 수를 출력
------------------------------------------------------------------

1. D[i]는 A[i-L+1] ~ A[i]
2. 길이 N의 배열의 각 원소에 대해 반복문 수행
3. 현재 i 위치 이전에 최솟값이 있는지 확인
4. 있다면 해당 값, 없다면 현재 값
5. 이전 값 중 i - L 이하인 위치는 제거


------------------------------------------------------------------------
"""