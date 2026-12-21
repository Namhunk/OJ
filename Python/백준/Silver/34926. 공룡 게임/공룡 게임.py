import sys
input = sys.stdin.readline

from collections import deque
def solve():
    pass

def main():
    # 2 <= K <= N <= 1e6
    N, K = map(int, input().strip().split())

    S = list(input().strip())

    visit = [False]*N

    q = deque([0])
    visit[0] = True
    while q:
        x = q.popleft()

        if x+1 < N and S[x+1] != '#' and visit[x+1] == False:
            visit[x+1] = True
            q.append(x+1)

        if x+K < N and S[x+K] != '#' and visit[x+K] == False:
            visit[x+K] = True
            q.append(x+K)

    if visit[N-1]:
        print('YES')
    else:
        print('NO')

if __name__ == '__main__':
    main()

'''
1번, N번을 제외한 나머지는 장애물이 있을 가능성이 있음

공룡은 1번에서 출발, N번까지 장애물이 놓인 칸을 밟지 않고 도착하면 클리어

1. i에서 i+1로 이동
2. i에서 i+K로 이동(단, N보다 큰 번호의 칸으로 이동 불가능)


'''