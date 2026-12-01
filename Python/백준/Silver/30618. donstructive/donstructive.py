import sys
import random, math
input = sys.stdin.readline

def solve():
    pass
    
def main():
    N = int(input().strip())

    left, right = [], []
    # N이 짝수일때, 홀수일때 구분
    for i in range(1, N+1, 2):
        left.append(i)

    for i in range(2, N+1, 2):
        right.append(i)

    right.sort(reverse=True)
    ans = left + right
    
    print(*ans)
        

if __name__ == '__main__':
    main()  

"""
중앙으로 갈수록 사용되는 횟수가 많아짐


"""