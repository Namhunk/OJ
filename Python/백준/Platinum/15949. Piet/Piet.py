import sys
input = sys.stdin.readline

from collections import deque
class Piet:
    def __init__(self, N, M, arr):
        self.N      = N
        self.M      = M
        self.arr    = arr
        self.num    = [[-1]*M for _ in range(N)]
        self.cnt    = 0
        self.move   = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        self.P      = {}

    def get_P(self):
        q = deque()
        for i in range(self.N):
            for j in range(self.M):
                if self.arr[i][j] == 'X' or self.num[i][j] != -1: continue

                self.num[i][j] = self.cnt
                best = [[(i, j), (i, j)] for _ in range(4)]
                q.append((i, j))

                while q:
                    x, y = q.popleft()

                    for r, c in self.move:
                        nx, ny = x+r, y+c
                        if not (0 <= nx < self.N and 0 <= ny < self.M and self.num[nx][ny] == -1): continue
                        if self.arr[i][j] != self.arr[nx][ny]: continue

                        self.num[nx][ny] = self.cnt
                        q.append((nx, ny))

                        for DP in range(4):
                            for CC in range(2):
                                if self.check_best((nx, ny), DP, CC) > self.check_best(best[DP][CC], DP, CC):
                                    best[DP][CC] = (nx, ny)

                self.P[self.cnt] = (self.arr[i][j], best)
                self.cnt += 1

    def check_best(self, p, DP, CC):
        a, b = self.move[DP]
        c, d = self.move[(DP + (1 if CC else 3)) % 4]
        ret = (p[0] * a + p[1] * b, p[0] * c + p[1] * d)

        return ret

    def get_answer(self):
        q = deque()
        ans = self.P[0][0]

        q.append((0, 0, 0, 0, 0))
        while q:
            x, y, DP, CC, t = q.popleft()
            if t >= 4: break

            key = self.num[x][y]
            nxt = self.check_nxt(key, DP, CC)

            if nxt[0]:
                key2 = self.num[nxt[1]][nxt[2]]
                ans += self.P[key2][0]
                q.append((nxt[1], nxt[2], DP, CC, 0))
                continue

            CC ^= 1
            nxt = self.check_nxt(key, DP, CC)
            if nxt[0]:
                key2 = self.num[nxt[1]][nxt[2]]
                ans += self.P[key2][0]
                q.append((nxt[1], nxt[2], DP, CC, 0))
                continue

            DP = (DP+1) % 4

            q.append((x, y, DP, CC, t+1))

        return ans

    def check_nxt(self, key, DP, CC):
        lx, ly = self.P[key][1][DP][CC]
        r, c   = self.move[DP]
        nx, ny = lx+r, ly+c

        if not (0<= nx < self.N and 0 <= ny < self.M and self.arr[nx][ny] != 'X'):
            return False, nx, ny

        return True, nx, ny

def main():
    N, M = map(int, input().strip().split())
    arr = [list(input().strip()) for _ in range(N)]

    piet = Piet(N, M, arr)
    piet.get_P()

    print(piet.get_answer())

if __name__ == '__main__':
    main()