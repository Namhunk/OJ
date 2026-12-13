import sys
input = sys.stdin.readline

def solve():
    pass


def main():
    # 1 <= N <= 1,000
    N = int(input().strip())

    # 1 <= A[i] <= 1,000
    A = list(map(int, input().strip().split()))

    DP = A[:]
    for i in range(N):
        for j in range(i):
            if A[j] < A[i]:
                DP[i] = max(DP[i], DP[j] + A[i])

    print(max(DP))
                    
if __name__ == '__main__':
    main()

'''
'''