import sys
input = sys.stdin.readline

from math import ceil, log2
def solve():
    pass


def main():
    # 1 <= N <= 250,000
    N = int(input().strip())

    # 1 <= A[i] <= 1,000,000
    A = list(map(int, input().strip().split()))

    prev = 0
    ans = 0
    for i in range(1, N):
        k = max(0, prev + ceil(log2(A[i-1]/A[i])))
        ans += k
        prev = k

    print(ans)
                    
if __name__ == '__main__':
    main()

'''
배열 A의 원소들을 오름차순으로 만드려 함

A[i]에 2를 곱하는 연산을 수행할 수 있음

A[i] <= A[i+1]을 만족시키도록

------------------------------------

N개의 원소를 하나씩 둘러보며
이전 값 보다 작은 경우만

A[i-1] * 2^prev_k <= A[i] * 2^k
prev_k + ceil(log2(A[i-1] / A[i])) <= k

k에 이전 k를 계속 더해줌
그럼 다음 k는 자동으로 이전 k와 같거나 더 큼
음수가 나오는 경우는 0으로
'''