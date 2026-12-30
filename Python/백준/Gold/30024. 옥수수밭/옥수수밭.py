import sys
import random
input = sys.stdin.readline

from heapq import heappush, heappop

def solve():
    pass

def main():
    # 1 <= N, M <= 1,000
    N, M = map(int, input().strip().split())
    A = []
    for _ in range(N):
        A.append(list(map(int, input().strip().split())))

    K = int(input().strip())

    # heap에 밭의 가장자리를 다 추가
    heap = []

    # 존재도 모름 = -1, 숫자 확인은 함 = 0, 방문  = 1
    visit = [[-1]*M for _ in range(N)]
    for j in range(M):
        if visit[0][j] == -1:
            visit[0][j] = 0
            heappush(heap, (-A[0][j], 0, j))

        if visit[N-1][j] == -1:
            visit[N-1][j] = 0
            heappush(heap, (-A[N-1][j], N-1, j))

    for i in range(N):
        if visit[i][0] == -1:
            visit[i][0] = 0
            heappush(heap, (-A[i][0], i, 0))

        if visit[i][M-1] == -1:
            visit[i][M-1] = 0
            heappush(heap, (-A[i][M-1], i, M-1))

    move = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    cnt = 0

    while cnt < K and heap:
        _, x, y = heappop(heap)
        cnt += 1

        print(x+1, y+1)

        for r, c in move:
            nx, ny = x+r, y+c

            if not (0 <= nx < N and 0 <= ny < M): continue
            if visit[nx][ny] < 0:
                visit[nx][ny] = 0
                heappush(heap, (-A[nx][ny], nx, ny))


if __name__ == '__main__':
    main()

'''
K그루의 옥수수만 수확

가장 가치가 높은 옥수수를 수확하는 과정을 K번 반복

[1  18  2   3   4]
[12 17  15  20  5]
[11 14  19  13  6]
[10 9   16  8   7]

1. 현재 이동할 수 있는 위치 들 중 가장 큰 값
2. K번을 다 쓸때까지

'''