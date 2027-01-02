import sys
import random
input = sys.stdin.readline

from collections import deque
def solve(I, start, end):
    visit = [[-1]*I for _ in range(I)]

    # 전체 방향 8가지 = 4 x 2
    dist = [(1, 2), (2, 1)] # 총 거리 각각 2가지
    dirs = [(-1, -1), (-1, 1), (1, -1), (1, 1)] # 방향 4가지

    sx, sy = start
    q = deque([(sx, sy)])
    visit[sx][sy] = 0

    while q:
        x, y = q.popleft()

        if (x, y) == end: return visit[x][y]

        for i in range(2):
            for j in range(4):
                nx = x + dist[i][0] * dirs[j][0]
                ny = y + dist[i][1] * dirs[j][1]

                if not (0 <= nx < I and 0 <= ny < I and visit[nx][ny] < 0):
                    continue

                visit[nx][ny] = visit[x][y] + 1
                q.append((nx, ny))
        
def main():
    T = int(input().strip())
    for _ in range(T):
        I = int(input().strip())
        start = tuple(map(int, input().strip().split()))
        end = tuple(map(int, input().strip().split()))

        print(solve(I, start, end))

if __name__ == '__main__':
    main()

'''
체스의 이동 방향

-2, -1
-1, -2

2, -1
1, -2

-2, 1
-1, 2

2, 1
1, 2

'''