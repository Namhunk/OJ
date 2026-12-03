import sys
input = sys.stdin.readline
sys.setrecursionlimit(10**6)

def solve(x, be): # 현재 정점, 이전 간선
    global ans, stack, visit, idx
    idx += 1
    visit[x] = low = idx

    for nx, ce in G[x]: # 다음 정점, 현재 간선
        if be == ce: continue # 두 간선이 다른경우
        if visit[nx] == 0: # 이전에 방문하지 않은 경우
            stack.append(ce)
            lx = solve(nx, ce) # 최소 정점 번호 반환
            low = min(low, lx) # 둘 중 작은 숫자
            if lx >= visit[x]:
                temp = []
                while 1:
                    e = stack.pop()
                    temp.append(e)
                    if e == ce: # 현재 간선과 동일하다면 사이클 완료
                        break

                if len(temp) < 2:
                    l = x
                    r = nx

                    if l > r:
                        l, r = r, l
                    ans.append((l, r))

        elif visit[nx] < visit[x]: # 이전에 방문한 위치라면
            stack.append(ce)
            low = min(low, visit[nx])

    return low



def main():
    global G, visit, stack, ans, idx
    # 1 <= V <= 100,000, 1 <= E <= 1,000,000
    V, E = map(int, input().strip().split())
    G = [[] for _ in range(V+1)]

    for i in range(E):
        A, B = map(int, input().strip().split())
        G[A].append((B, i))
        G[B].append((A, i))

    visit = [0]*(V+1)   # 정점 방문 기록
    stack = []          # 간선 방문 기록
    ans = []            # 정답 배열
    idx = 0             # 방문 순서 정보

    for i in range(1, V+1):
        if visit[i] == 0: # 방문하지 않은 정점들에 대해 수행
            solve(i, -1)

    print(len(ans))
    for a, b in sorted(ans):
        print(a, b)


if __name__ == '__main__':
    main() 

"""
그래프가 주어졌을 때, 단절선을 모두 구해 출력

단절선이란 그 간선을 제거했을 떄, 그래프가 두 개 또는 그 이상으로 나누어지는 간선을 말함

---------------------------

사이클에 포함되지 않는 간선만 지운다?

1. 제거해야하는 간선을 알아야함 -> 간선에 고유한 idx 부여
2. 방문하지 않은 모든 정점에 대해 수행
3. 
"""