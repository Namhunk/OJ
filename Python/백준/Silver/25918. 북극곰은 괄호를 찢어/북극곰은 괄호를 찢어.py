import sys
input = sys.stdin.readline

def solve():
    pass


def main():
    N = int(input().strip())
    S = list(input().strip())

    ans = 1

    stack = []
    for i in range(N):
        if not stack:
            stack.append(S[i])
            continue

        if stack[-1] != S[i]:
            stack.pop()
        else:
            stack.append(S[i])
            ans = max(ans, len(stack))

    print(ans if not stack else -1)

if __name__ == '__main__':
    main()

'''

S 형태의 문자열을 만들기 위한 날짜



'''