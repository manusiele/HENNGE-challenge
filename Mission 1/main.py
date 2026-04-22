import sys
import functools


def main():
    lines = sys.stdin.read().splitlines()
    idx = [0]

    def next_line():
        line = lines[idx[0]]
        idx[0] += 1
        return line

    def process(n, acc):
        if n == 0:
            return acc
        x = int(next_line())
        raw = next_line().split()
        if len(raw) != x:
            return process(n - 1, acc + [-1])
        non_pos = list(filter(lambda v: int(v) <= 0, raw))
        total = functools.reduce(lambda s, v: s + int(v) ** 4, non_pos, 0)
        return process(n - 1, acc + [total])

    n = int(next_line())
    results = process(n, [])
    sys.stdout.write('\n'.join(map(str, results)) + '\n')


if __name__ == "__main__":
    main()
