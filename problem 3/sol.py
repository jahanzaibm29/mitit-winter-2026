import sys
def test(n,arr):
    i=0
    timestamp=10**9
    while True:
        if n==sum(arr):
            pos = (timestamp+1) % n
            return (i+pos)% n
        else:
            temp=i
            i=(i+arr[i]) % n
            arr[temp]=max(arr[temp]-1,1)
            timestamp-=1

def solve():
    lines = sys.stdin.read().strip().splitlines()
    idx = 0

    testcases = int(lines[idx])

    idx += 1
    results = []
    for _ in range(testcases):
        idx += 1
        jumps = list(map(int, lines[idx].split(' ')))
        n=len(jumps)
        results.append(test(n,jumps))
        idx += 1

    print("\n".join(results))

if __name__ == "__main__":
    solve()