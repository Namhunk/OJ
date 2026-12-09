import sys
input = sys.stdin.readline

def main():
    # 1 <= N <= 1,000,000, 1 <= K <= 100,000
    N, K = map(int, input().strip().split())

    # 1 <= S[i] <= 1e6
    S = list(map(int, input().strip().split()))

    arr = [0]
    cnt = 0
    # 각 구간별 연속된 짝수의 개수
    for i in range(N):
        if S[i] % 2 == 0:
            cnt += 1
        else:
            arr.append(cnt)
            cnt = 0

    if cnt:
        arr.append(cnt)

    # 짝수 개수의 누적합
    for i in range(1, len(arr)):
        arr[i] += arr[i-1]

    # 정답
    ans = 0
    for i in range(1, len(arr)):
        ans = max(ans, arr[i] - arr[max(0, i-(K+1))])

    print(ans)

if __name__ == '__main__':
    main()

'''
수열 S에서 최대 K번 원소를 삭제한 수열에서
짝수로 이루어져 있는 연속한 부분수열 중 가장 긴 길이를 구해보자

--------------------------------------------------------------

수열 S에서 최대 K번 원소를 삭제한 수열에서 짝수로 이루어져 있는 연속한 부분 수열 중
가장 긴 길이를 구해보자

최대 K번 사용해야 하므로

연속된 짝수의 개수를 구하고
각 구간에서 주변 K를 지우는게 이득인지 아닌지를 판단 후 제거


'''