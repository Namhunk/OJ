import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    s = list(input().strip())
    ans = ''
    for i in s:
        if i.islower():
            ans += i.upper()
        else:
            ans += i.lower()

    print(ans)

if __name__ == '__main__':
    main() 

"""
"""