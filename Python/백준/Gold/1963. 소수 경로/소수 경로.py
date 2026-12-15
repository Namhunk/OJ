import sys
input = sys.stdin.readline
from collections import deque

MAX = 10_000
arr = [0, 0] + [1]*(MAX-1)
P = []
for i in range(2, MAX+1):
    if arr[i]:
        for j in range(i*2, MAX+1, i):
            if arr[j]:
                arr[j] = 0

        if i >= 1000:
            P.append(i)

def solve(A, B):
    visit = {i: float('inf') for i in P}
    visit[A] = 0

    q = deque([A])
    while q:
        x = q.popleft()
        for i in range(4):
            for j in range(10):
                if i == 0 and j == 0: continue
                nx = pow(10, 3-i) * j
                nx += x % pow(10, 3-i)
                nx += x // pow(10, 3-i+1) * pow(10, 3-i+1)
                
                if arr[nx] == 0: continue

                if visit[nx] > visit[x]+1:
                    visit[nx] = visit[x]+1
                    q.append(nx)

    return visit[B]

def main():
    T = int(input().strip())

    for _ in range(T):
        A, B = map(int, input().strip().split())
        print(solve(A, B))


                    
if __name__ == '__main__':
    main()

'''

'''