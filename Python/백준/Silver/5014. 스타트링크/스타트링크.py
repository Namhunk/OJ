import sys
import random
input = sys.stdin.readline

from collections import deque
def solve():
    pass

def main():
    # 1 <= S, G, F <= 1,000,000
    F, S, G, U, D = map(int, input().strip().split())

    visit = [-1] * (F+1)
    visit[S] = 0

    q = deque([S])
    while q:
        x = q.popleft()

        if 1 <= x+U <= F and visit[x+U] < 0:
            visit[x+U] = visit[x]+1
            q.append(x+U)

        if 1 <= x-D <= F and visit[x-D] < 0:
            visit[x-D] = visit[x]+1
            q.append(x-D)

    if visit[G] < 0:
        print("use the stairs")
    else:
        print(visit[G])

if __name__ == '__main__':
    main()

'''
전체 층 F
목표 G
현재 S
U 올라가는 크기
D 내려가는 크기



'''