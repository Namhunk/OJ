import sys
input = sys.stdin.readline

def main():
    # 2 <= N <= 200,000
    N = int(input().strip())

    # 0 <= A[i] <= 1e9
    A = sorted(list(map(int, input().strip().split())))

    mex = 0
    ans = A[N-1]
    l, r = -1, N-1

    lr = 0
    while l < r:
        if lr == 0:
            l += 1

            if mex == A[l]:
                mex += 1

        else:
            r -= 1

        ans = max(ans, A[r] + mex)
        lr ^= 1

    while mex < N and A[mex] == mex:
        mex += 1

    ans = max(ans, A[N//2] + mex)

    print(ans)

if __name__ == '__main__':
    main() 

"""
서로 다른 음이 아닌 정수 N개로 이루어진 수열 A가 주어짐
A의 비어 있지 않은 모든 부분수열 B에 대해, med(B) + mex(B)의 최댓값을 구해라


각 원소의 위치적 순서만 보장된다면 B는 A의 부분수열이 될 수 있음

med(X)는 수열 X의 중앙값으로 X에서 |X| // 2 + 1 번째로 작은 원소를 의미
mex(X)는 수열 X에 포함되지 않는 가장 작은 음이아닌 정수를 의미

모든 A[i]는 서로 다름

-----------------------------------------------------------------------------

N의 최소는 2
0, 1
mex의 초기값은 0도 가능

"""