import sys
import random
input = sys.stdin.readline

from heapq import heappush, heappop
def solve(N, X, G):
    visit = [float('inf')] * (N+1)
    visit[X] = 0

    heap = [(0, X)]
    while heap:
        d, x = heappop(heap)

        if d > visit[x]: continue
        for nx in G[x]:
            if d+1 >= visit[nx]: continue
            visit[nx] = d+1
            heappush(heap, (d+1, nx))

    return visit

def main():
    # 2 <= N <= 300,000, 1 <= M <= 1,000,000, 1 <= K <= 300,000, 1 <= X <= N
    N, M, K, X = map(int, input().strip().split())

    G = [[] for _ in range(N+1)]
    for _ in range(M):
        A, B = map(int, input().strip().split())
        G[A].append(B)

    visit = solve(N, X, G)
    ans = []
    for i in range(1, N+1):
        if visit[i] == K:
            ans.append(i)

    if not ans:
        print(-1)
    else:
        for i in ans:
            print(i)

if __name__ == '__main__':
    main()

'''
M개의 단방향 도로가 존재
모든 도로 거리 1


'''