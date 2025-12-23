grid = dict()
maxrow, maxcol = 0, 0
with open('input07.txt') as fp:
    for r, line in enumerate(fp):
        for c, x in enumerate(line.strip('\n')):
            grid[(r, c)] = x
            maxrow = max(maxrow, r)
            maxcol = max(maxcol, c)
            if x == 'S':
                start = (r, c)

def count_splits(start):
    beams = [start]
    struck = set()
    while beams:
        r, c = beams.pop()
        while (r, c) in grid:
            if grid[(r, c)] == '^':
                if (r, c) not in struck:
                    struck.add((r, c))
                    beams.extend([(r, c+1), (r, c-1)])
                break
            r += 1
    return len(struck)

import functools
@functools.cache
def count_paths(start):
    r, c = start
    while (r, c) in grid:
        if grid[(r, c)] == '^':
            return count_paths((r, c+1)) + count_paths((r, c-1))
        r += 1
    return 1

print(count_splits(start))
print(count_paths(start))
