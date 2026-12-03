import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    G = input().strip()
    ans = None

    num = {'A': 4.0, 'B': 3.0, 'C': 2.0, 'D': 1.0}
    num2 = {'+': 0.3, '0': 0.0, '-': -0.3}

    if G[0] == 'F':
        print(0.0)
    else:
        print(num[G[0]] + num2[G[1]])

if __name__ == '__main__':
    main() 

"""
"""