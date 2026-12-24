import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    # 2 <= n <= 1e6
    n = int(input().strip())

    visit = {}
    for _ in range(n):
        name, v = input().strip().split()

        visit[name] = 1 if v == "enter" else 0

    ans = sorted([(name, v) for name, v in visit.items()], reverse=True)
    for name, v in ans:
        if v:
            print(name)

if __name__ == '__main__':
    main()

'''

'''