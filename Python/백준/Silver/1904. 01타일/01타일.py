import sys
input = sys.stdin.readline

def solve():
    pass


def main():
    N = int(input().strip())
    MOD = 15746

    DP = [0]*(N+2)
    DP[1] = 1
    DP[2] = 2

    for i in range(3, N+1):
        DP[i] = (DP[i-1] % MOD  + DP[i-2] % MOD) % MOD

    print(DP[N])

if __name__ == '__main__':
    main()

'''
N
1 = 1
2 = 2
3 = 3
4 = 5
5 = 8
6 = 13

DP[N] = DP[N-1] + DP[N-2]
'''