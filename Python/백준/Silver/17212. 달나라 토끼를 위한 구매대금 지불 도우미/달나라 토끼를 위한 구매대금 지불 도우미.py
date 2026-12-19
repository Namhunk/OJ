import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    # 0 <= N <= 1e5
    N = int(input().strip())
    arr = [float('inf')]*(N+1) # N원까지의 동전 최소 개수
    arr[0] = 0

    for i in range(1, N+1):
        if i-1 >= 0:
            arr[i] = min(arr[i], arr[i-1]+1)

        if i-2 >= 0:
            arr[i] = min(arr[i], arr[i-2]+1)

        if i-5 >= 0:
            arr[i] = min(arr[i], arr[i-5]+1)

        if i-7 >= 0:
            arr[i] = min(arr[i], arr[i-7]+1)

    print(arr[N])

if __name__ == '__main__':
    main()

'''
1, 2, 5, 7원

동전의 최소 개수

가격 N이 주어짐


'''