import sys

def p2(grid):
    rows = len(grid)
    cols = len(grid[0])
    squares = 0
    for r1 in range(rows):
        for c1 in range(cols):
            if grid[r1][c1] == '#':
                for r2 in range(r1, rows):
                    for c2 in range(c1+1, cols):
                        if grid[r2][c2] == '#':
                            dr = (r2 - r1)
                            dc = (c2 - c1)

                            rotated_r = dc
                            rotated_c = -dr

                            r3 = r1 + rotated_r
                            c3 = c1 + rotated_c
                            r4 = r2 + rotated_r
                            c4 = c2 + rotated_c

                            if not (0 <= r3 < rows and 0 <= c3 < cols):
                                continue
                            if not (0 <= r4 < rows and 0 <= c4 < cols):
                                continue

                            if grid[r3][c3] == '#' and grid[r4][c4] == '#':
                                squares += 1
    return squares

def p1(grid):
    rows = len(grid)
    cols = len(grid[0])
    squares = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '#':
                for i in range(c+1, cols):
                    if grid[r][i] == '#':
                        side_len = i - c
                        if r + side_len >= rows: break
                        elif grid[r+side_len][c] == '#' and grid[r+side_len][i] == '#':
                            squares += 1
    return squares

if __name__ == '__main__':
    with sys.stdin as f:
        grid = [line.strip() for line in f.readlines()]

    print(p1(grid))
    print(p2(grid))