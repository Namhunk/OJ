import sys
input = sys.stdin.readline

def solve():
    pass

def main():
    # A @ B =   (A+B) x (A-B)
    A, B = map(int, input().strip().split())
    print(A**2 - B**2)
    

if __name__ == '__main__':
    main() 

"""
"""