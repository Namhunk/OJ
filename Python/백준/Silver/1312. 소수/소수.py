import sys
input = sys.stdin.readline

def main():
    A, B, N = map(int, input().strip().split())

    ans = A * pow(10, N-1, B) % B
    print(ans * 10 // B) # 마지막 몫은 마지막 값의 나머지를 나눠야 함


if __name__ == '__main__':
    main() 

"""


"""