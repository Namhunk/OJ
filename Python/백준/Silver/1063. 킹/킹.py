import sys
input = sys.stdin.readline

def solve():
    pass


def main():
    K, R, N = input().strip().split()
    N = int(N)
    Kx = ord(K[0]) - 64
    Ky = int(K[1])

    Rx = ord(R[0]) - 64
    Ry = int(R[1])

    dirs = {
        'R': (1, 0),
        'L': (-1, 0),
        'B': (0, -1),
        'T': (0, 1),
        'RT': (1, 1),
        'LT': (-1, 1),
        'RB': (1, -1),
        'LB': (-1, -1)
    }

    for _ in range(N):
        d = input().strip()
        dx, dy = dirs[d]

        if not (0 < Kx+dx <= 8 and 0 < Ky+dy <= 8): continue
        if (Kx+dx, Ky+dy) == (Rx, Ry):
            if not (0 < Rx+dx <= 8 and 0 < Ry+dy <= 8): continue

            Rx += dx
            Ry += dy

        Kx += dx
        Ky += dy

    K_ans = chr(Kx+64) + str(Ky)
    R_ans = chr(Rx+64) + str(Ry)
    print(K_ans)
    print(R_ans)

if __name__ == '__main__':
    main()

'''
킹, 돌 의 마지막 위치

'''