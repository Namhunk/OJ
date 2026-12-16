import sys
input = sys.stdin.readline

def solve(N, K, A):
    pass


def main():
    N, K = map(int, input().strip().split())
    A = list(map(int, input().strip().split()))

    MAX = -1

    for i in range(N):
        if MAX - A[i] > K:
            print("NO")
            return

        MAX = max(MAX, A[i])

    print("YES")

if __name__ == '__main__':
    main()

'''
결국 순서대로 정렬하는것

1. 앞에서부터 최대 값을 찾음
2. 현재 값이 이전 최대값 보다 크다면 교환이 일어나지 않음
3. 현재 값이 이전 최대값보다 작다면 교환이 일어나야함
4. 이때 두 값의 차이가 k 이하인지 확인

'''