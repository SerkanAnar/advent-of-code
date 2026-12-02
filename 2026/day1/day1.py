from collections import Counter
import math
import sys

def p1(IDs):
    c = Counter(IDs)
    most_common = c.most_common(3)
    result = math.prod(t[0] for t in most_common)
    return result

def p2(IDs):
    c = Counter(IDs)
    freq = c.most_common()
    least_common = freq[-3:]
    result = math.prod(t[0] for t in least_common)
    return result

if __name__ == '__main__':
    with sys.stdin as f:
        IDs = [int(line.strip()) for line in f.readlines()]

    print(p1(IDs))
    print(p2(IDs))