import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    # 1 <= N <= 10,000,000
    N = int(input().strip())

    DP = [0]*(N+1)
    DP[1] = 1
    DP[2] = 2

    for i in range(3, N+1):
        DP[i] = (DP[i-1] % 10 + DP[i-2] % 10) % 10

    print(DP[N])

if __name__ == '__main__':
    main()

'''
자리를 벗어나지 않고 악수하는 방법의 수

N
1 = 1
2 = 2
3 = 3
4 = 5
5 = 8
'''