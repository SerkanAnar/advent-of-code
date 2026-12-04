import sys
from collections import defaultdict

def min_instr(barcode):
    for k in range(1, len(barcode)+1):
        groups = defaultdict(list)
        for i, c in enumerate(barcode):
            groups[i%k].append(c)
        valid = all(len(set(c for c in chars if c != '?')) <= 1 for chars in groups.values())
        if valid:
            return k

def p1(barcodes):
    return sum(min_instr(b) for b in barcodes)

def p2(barcodes):
    barcode = "".join(barcodes)
    return min_instr(barcode)

if __name__ == '__main__':
    with sys.stdin as f:
        barcodes = [line.strip() for line in f.readlines()]

    print(p1(barcodes))
    print(p2(barcodes))