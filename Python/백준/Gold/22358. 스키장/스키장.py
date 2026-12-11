import sys
input = sys.stdin.readline

def solve():
    pass


def main():
    N, M, K, S, T = map(int, input().strip().split())

    down = [[] for _ in range(N+1)]
    up   = [[] for _ in range(N+1)]

    for _ in range(M):
        a, b, t = map(int, input().strip().split())
        down[a].append((b, t))
        up[b].append(a)

    arr = [[-1]*(N+1) for _ in range(K+1)]
    arr[0][S] = 0 # 시작 위치 0 처리

    for k in range(K+1):
        for x in range(1, N+1):
            if arr[k][x] < 0: continue # 이동 가능한 조건

            # 내려감
            for nx, nt in down[x]:
                arr[k][nx] = max(arr[k][nx], arr[k][x] + nt)

            # 올라감
            if k < K:
                for nx in up[x]:
                    arr[k+1][nx] = max(arr[k+1][nx], arr[k][x])


    ans = -1
    for k in range(K+1):
        ans = max(ans, arr[k][T])

    print(ans)


if __name__ == '__main__':
    main()

'''
각 지점은 1 ~ N 숫자
고도가 낮아질수록 숫자가 커짐

최대 몇 시간동안 스키를 탈 수 있는지 하나의 정수로 출력

--------------------------------------------------------------------------------

1. down의 경우 a -> b, a < b를 항상 만족
2. 
'''