import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

MAX = 200_000 # N의 최대 크기
G = [[] for _ in range(MAX+1)]
visit = [False]*(MAX+1)

def solve(cur, x):
    if cur != x:
        for nx in G[cur]:
            if nx == x: continue
            if visit[nx] == False:
                visit[nx] = True
                solve(nx, x)    

def main():
    # 1 <= N <= 200,000
    N = int(input().strip())

    for _ in range(N-1):
        u, v = map(int, input().strip().split())
        G[u].append(v)
        G[v].append(u)

    a, b, x = map(int, input().strip().split())
    visit[a] = True
    solve(a, x)

    visit[b] = True
    solve(b, x)

    visit[x] = False
    print(visit[1:N+1].count(False))

if __name__ == '__main__':
    main()

'''
트리의 루트로 가능한 정점 후보의 개수를 출력
LCA(a, b) = x

----------------------------------------------------

1. x 에서 a, b로 가는 경로를 찾음
2. 해당 경로와 연결된 하위 정점들은 전부 루트가 될 수 없음
3. a, b 각각 연결된 모든 정점을 True처리(x를 만나기 전까지)

1
2
3 4
5
6
7
'''