import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    # 1 <= N <= 200,000
    N = int(input().strip())

    arr = [0] + list(map(int, input().strip().split()))

    DP = [0]*(N+1)
    DP[N] = 1

    for i in range(N-1, 0, -1):
        nxt = arr[i]
        if nxt+i+1 <= N:
            DP[i] = DP[nxt+i+1] + 1
        else:
            DP[i] = 1

    print(*DP[1:])


if __name__ == '__main__':
    main()

'''

'''