import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    N = int(input().strip())

    DP = [0]*(N+2)
    DP[1] = 1
    DP[2] = 1

    for i in range(3, N+1):
        DP[i] = DP[i-1] + DP[i-2]

    print(DP[N])

if __name__ == '__main__':
    main()

'''
N
1 = 1
2 = 1
3 = 2
4 = 3
5 = 5
6 = 8
7 = 13
'''