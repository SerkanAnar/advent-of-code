import sys
from itertools import product, chain

def handle_instruction(current_value, current_instr):
    if current_value == 0 and current_instr.isnumeric():
        return int(current_instr)
    
    elif current_value != 0 and current_instr.isnumeric():
        return int(str(current_value) + current_instr)

    elif current_instr.startswith('*'):
        return current_value * int(current_instr[1:])

    elif current_instr.startswith('/'):
        return current_value // int(current_instr[1:])

    elif current_instr[1:3] == '->':
        temp_str = str(current_value)
        result = int(temp_str.replace(f'{current_instr[0]}',  f'{current_instr[3]}'))
        return result

    elif current_instr == 'oct':
        return int(format(current_value, 'o'))

    elif current_instr == 'bksp':
        if len(str(current_value)) == 1:
            return 0
        else:
            str_value = str(current_value)
            return int(str_value[:len(str_value)-1])

def parse_current(instruction):
    return instruction[1:len(instruction)-1]

def p1(sequences):
    obtainable = set()
    for sequence in sequences: 
        current_value = 0
        if len(sequence) == 0:
            obtainable.add(0)
            continue

        for instr in sequence:
            current_instr = parse_current(instr)
            current_value = handle_instruction(current_value, current_instr)

        obtainable.add(current_value)
    return sum(obtainable)

if __name__ == '__main__':
    with sys.stdin as f:
        line = f.readline().strip()
    buttons = line.split(' ')
    sequences = list(chain.from_iterable(product(buttons, repeat=r) for r in range(4)))

    print(p1(sequences))