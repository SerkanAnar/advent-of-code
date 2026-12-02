import sys

pos = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6
}

distances = {
    'r': 6,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def helper(ch):
    return distances[ch]

def alg(program):
    curr = 'r'
    total_steps = 0
    for c in program:
        if c == curr:
            total_steps += 6
            continue
        circular = 6 if pos[c] < pos[curr] else 0
        steps = pos[c] - pos[curr] + circular
        total_steps += steps
        curr = c
    return total_steps

def p1(program):
    return alg(program)

def p2(program):
    return alg("".join(sorted(program, key=helper, reverse=True)))

if __name__ == '__main__':
    with sys.stdin as f:
        program = f.readline().strip()

    print(p1(program))
    print(p2(program))