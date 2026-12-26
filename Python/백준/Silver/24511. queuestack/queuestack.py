import sys
import random
input = sys.stdin.readline

def solve():
    pass

def main():
    # 1 <= N <= 1e5
    N = int(input().strip())

    A = list(map(int, input().strip().split()))
    B = list(map(int, input().strip().split()))

    # 1 <= M <= 100000
    M = int(input().strip())

    C = list(map(int, input().strip().split()))

    ans = []
    for i in range(N-1, -1, -1):
        if A[i] == 0:
            ans.append(B[i])

    # M번 수행하면 리턴개수는 M개
    for i in range(M):
        ans.append(C[i])

    print(*ans[:M])
    
if __name__ == '__main__':
    main()

'''
각 자료구조에는 한 개의 원소가 있음

A = 0 1 1 0
B = 1 2 3 4

2 2 3 4 - 1
2 2 3 4 - 1
2 2 3 4 - 1
2 2 3 1 - 4

------------------------------------------------------------
1. A[i] = 1 인 위치들은 값이 변하지 않음
2. A[i] = 0 인 위치들만 값을 가져옴 길이를 유지하며 값을 뺌


'''