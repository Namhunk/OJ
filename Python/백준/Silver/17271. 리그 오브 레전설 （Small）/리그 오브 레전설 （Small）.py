import sys
input = sys.stdin.readline

from collections import deque
def solve():
    pass

def main():
    # 1 <= N <= 10,000, 2 <= M <= 100
    N, M = map(int, input().strip().split())

    MOD = 1_000_000_007

    arr = [1]*M + [0]*(N-M+1)

    # M초 전까지는 A밖에 못나옴
    # M초 부터 2개

    for i in range(M, N+1):
        arr[i] = (arr[i-M] % MOD + arr[i-1] % MOD) % MOD

    print(arr[N])

if __name__ == '__main__':
    main()

'''

N초동안 싸움

A, B 스킬 사용

A = 1초
B = M초

시전 중 다른 스킬은 사용 불가

M초 전까지는 1개

N = 5, M = 2
1 = 1
2 = 2
3 = 3
4 = 5
5 = 8

N = 5, M = 3
1 = 1
2 = 1
3 = 2
4 = 3
5 = 4

arr[i] = arr[i-1] + arr[i-M]
'''