from operator import mul
from functools import reduce
def product(xs): return reduce(mul, xs)

maxrow, maxcol = 0, 0
grid = dict()
opindex = set()
with open('input06.txt') as fp:
    for r, line in enumerate(fp):
        for c, x in enumerate(line.strip('\n')):
            if x != ' ':
                grid[(r, c)] = x
            maxrow = max(maxrow, r)
            maxcol = max(maxcol, c)
            if x == '+' or x == '*':
                opindex.add(c)

submaxrow, submaxcol = 0, 0
subgrid = dict()
for r in range(maxrow+1):
    line = ''.join(grid.get((r, c), ' ') for c in range(maxcol+1))
    for c, x in enumerate(line.strip().split()):
        subgrid[(r, c)] = x
        submaxrow = max(submaxrow, r)
        submaxcol = max(submaxcol, c)

total = 0
for col in range(0, submaxcol+1):
    vals = [int(subgrid[r, col]) for r in range(submaxrow)]
    if subgrid[submaxrow, col] == '+':
        total += sum(vals)
    elif subgrid[submaxrow, col] == '*':
        total += product(vals)
    else:
        print('panic')
print(total)

vals = []
total = 0
for c in range(maxcol, -1, -1):
    digits = [grid.get((r, c), '') for r in range(maxrow)]
    val = ''.join(digits)
    if val != '': vals.append(int(val))
    if c in opindex:
        if grid[(maxrow, c)] == '+':
            total += sum(vals)
        elif grid[(maxrow, c)] == '*':
            total += product(vals)
        else:
            raise ValueError
        vals = []
print(total)

# whoops... assumed there'd only be 3 rows before the operators, like the e.g.
