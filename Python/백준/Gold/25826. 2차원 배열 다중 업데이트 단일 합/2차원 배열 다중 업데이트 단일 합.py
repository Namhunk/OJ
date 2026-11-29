import sys
import random, math
input = sys.stdin.readline

def solve(a, b, c, d, arr):
    for i in range(a, c+1):
        for j in range(b, d+1):
            arr[i][j] += arr[i-1][j] + arr[i][j-1] - arr[i-1][j-1]

    return arr

def main():
    # 1 <= n <= 1,000, 1 <= m <= 300,000
    n, m = map(int, input().strip().split())

    A = [[0]*(n+2)]
    for _ in range(n):
        row = [0] + list(map(int, input().strip().split())) + [0]
        A.append(row)

    A.append([0]*(n+2))

    arr = [[0]*(n+2) for _ in range(n+2)]
    for _ in range(m):
        q = list(map(int, input().strip().split()))

        if q[0] == 1:
            a, b, c, d, k = q[1:]
            arr[a+1][b+1] += k
            arr[a+1][d+2] -= k
            arr[c+2][b+1] -= k
            arr[c+2][d+2] += k
        else:
            a, b, c, d = q[1:]
            arr = solve(1, 1, n+1, n+1, arr)
            ans = 0

            for i in range(a+1, c+2):
                A_row, arr_row = A[i], arr[i]
                ans += sum(A_row[b+1: d+2]) + sum(arr_row[b+1: d+2])

            print(ans)

if __name__ == '__main__':
    main()  

"""
크기가 n x n인 정수형 2차원 배열 A가 주어짐
배열의 원소는 A[0][0] ~ A[n-1][n-1]

배열 A에 대한 m개의 질의가 저장된 B가 주어짐
B는 두가지 유형
1. 1 i[1] j[1] i[2] j[2] k : i[1] <= i <= i[2], j[1] <= j <= j[2]인 A[i][j]에 K를 더한다
2. 2 i[1] j[1] i[2] j[2]: i[1] <= i <= i[2], j[1] <= j <= j[2] 인 A[i][j]의 합을 출력한다
단, 배열 B에는 유형 2의 질의가 마지막에 1개만 저장됨

0   0   0   0   0   0
0   3   3   2   0   0
0   3   3   2   0   0
0   2   2   1   0   0
0   -2  0   0   0   0
0   0   0   0   0   0
"""