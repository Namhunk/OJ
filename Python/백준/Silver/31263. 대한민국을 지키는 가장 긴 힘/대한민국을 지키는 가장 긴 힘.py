import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    # 1 <= N <= 5,000
    N = int(input().strip())

    S = input().strip()
    arr = [0]*(N+1)
    arr[N] = 0

    r = N-1
    while r >= 0:
        m = 1
        arr[r] = arr[r+1]+1
        for i in range(1, 3):
            if r-i < 0: break
            if S[r-i] == '0': continue
            if not (1 <= int(S[r-i:r+1]) <= 641): break
            arr[r-i] = arr[r]
            m = i+1

        r -= m

    print(arr[0])

if __name__ == '__main__':
    main()

'''
전역일 페이퍼를 작성한 병사 수의 최솟값

길이 N의 문자열에서 최소 1개, 최대 3개씩 숫자를 끊었을때
1이상 641이하의 숫자이고 001, 01, 등 앞에 0이 없는 숫자인 경우 가능한것으로 판단

1. 현재 위치를 시작 지점으로 가질 수 있는지
'''