import sys
import random
input = sys.stdin.readline

def solve():
    pass

def main():
    # 1 < = len(S) <= 100,000
    S = list(input().strip())
    N = len(S)

    stack = [S[0]]
    ans = 0
    for i in range(1, N):
        if S[i] == ')':
            stack.pop()
            if S[i-1] == '(':
                ans += len(stack)
            else:
                ans += 1

        else:
            stack.append(S[i])
    
    print(ans)
if __name__ == '__main__':
    main()

'''

1. 모든 막대 구간은 레이저를 포함해야함
2. 현재 레이저라면 스택에 담긴 길이만큼 정답에 더함, 닫는 괄호일때 이전 위치가 여는 괄호
3. 어떤 막대의 구간이 끝났다면 +1, 닫는 괄호일때 이전위치가 닫는 괄호

'''