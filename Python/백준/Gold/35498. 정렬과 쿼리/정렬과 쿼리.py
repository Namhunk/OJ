import sys
input = sys.stdin.readline

def update(k, v):
    global cnt, diff

    cnt -= (diff[k] < 0) # 제거
    diff[k] += v
    cnt += (diff[k] < 0) # 추가

def main():
    global cnt, diff
    N, Q = map(int, input().strip().split())
    A = list(map(int, input().strip().split()))

    diff = [A[k+1] - A[k] for k in range(N-1)]
    cnt = sum(i < 0 for i in diff)

    for _ in range(Q):
        q = list(map(int, input().strip().split()))

        if q[0] == 1:
            i, j, v = q[1:]

            if i > 1:
                update(i-2, v)

            if j < N:
                update(j-1, -v)

        else:
            print('YES' if cnt == 0 else  'NO')
    
if __name__ == '__main__':
    main() 

"""
증가 정보를 가지고

구간의 경계에 대한 검사만 한다면?
구간 내부는 동일한 숫자로 연산되므로 건드릴 필요가 없음
-> 그렇다면 연속된 두 숫자의 차이를 구해서, 경계에만 v를 연산해 준다면?(구간 내부의 차이는 이전과 동일)

"""