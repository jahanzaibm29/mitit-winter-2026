import sys
def test(a,b,c):
    while True:
        if a == 0 and b == 0 and c == 0:
            return "YES"
        if a > 0 and a <= b:
            temp = a
            a = 0
            b -= temp
        elif c > 0 and c <= b:
            temp = c
            c = 0
            b -= temp
        elif b > 0:
            if b <= a:
                temp = b
                b = 0
                a -= temp
            elif b <= c:
                temp = b
                b = 0
                c -= temp
            else:
                return "NO"
        else:
            return "NO"


def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    answer =[]
    for _ in range(testcases):
        print()
        piles = list(map(int, lines[idx].split(" "))) # [ 1, 2, 3 ]
        a,b,c=piles[0],piles[1],piles[2]
        answer.append(test(a,b,c)) 

        idx += 1
    print("\n".join(answer))

if __name__ == "__main__":
    solve()