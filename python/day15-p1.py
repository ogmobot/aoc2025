def bracket_jumps(s):
    bstack = []
    res = dict()
    for i, c in enumerate(s):
        if c == '[':
            bstack.append(i)
        if c == ']':
            j = bstack.pop()
            res[j] = i+1
            res[i] = j
    assert len(bstack) == 0, 'unbalanced brackets'
    return res

program = '++++++++++++>+<[->[->++<]>[-<+>]<<]>.>++++[->+++++<]>>+<[->[->+++<]>[-<+>]<<]>[-<<+>>]<<<[->[->+>+<<]>[-<+>]<<]>>>.'
program = input('Program: ') or program
            
from collections import defaultdict
memory = defaultdict(int)
memptr = 0
jumps = bracket_jumps(program)
i = 0
while i < len(program):
    instr = program[i]
    i += 1
    match instr:
        case '+':
            memory[memptr] += 1
        case '-':
            memory[memptr] -= 1
        case '<':
            memptr -= 1
        case '>':
            memptr += 1
        case '[':
            if memory[memptr] == 0:
                i = jumps[i-1]
        case ']':
            i = jumps[i-1]
        case '.':
            print(memory[memptr])
            # Stop after first output
            break
