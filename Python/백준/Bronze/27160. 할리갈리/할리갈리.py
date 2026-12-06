import sys
input = sys.stdin.readline

def main():
    N = int(input().strip())
    card = {'STRAWBERRY': 0, 'BANANA': 0, 'LIME': 0, 'PLUM': 0}
    for _ in range(N):
        q = list(input().strip().split())
        card[q[0]] += int(q[1])

    ans = list(card.values()).count(5)
    print("YES" if ans else 'NO')

if __name__ == '__main__':
    main() 

"""

"""