import z3
import re

def process_line(line):
    m = re.search(r'\[(.*)\] (.*) \{(.*)\}', line)
    lights = m.group(1)
    buttons = []
    for b in m.group(2).split(' '):
        buttons.append(tuple(int(x) for x in b.lstrip('(').rstrip(')').split(',')))
    joltage = tuple(int(x) for x in m.group(3).split(','))
    p1 = solve_p1(buttons, lights)
    p2 = solve_p2(buttons, joltage)
    return (p1, p2)

def toggle(c):
    return {'#':'.', '.':'#'}[c]

def solve_p1(buttons, lights):
    xq = [(0, '.'*len(lights))]
    seen = set()
    while xq:
        presses, pattern = xq.pop(0)
        if pattern == lights: return presses
        if pattern in seen: continue
        seen.add(pattern)
        for b in buttons:
            newpattern = ''.join((toggle(c) if i in b else c)
                                 for i, c in enumerate(pattern))
            xq.append((presses + 1, newpattern))
    return None

def solve_p2(buttons, target):
    presses = [z3.Int(f'x{i}') for i, _ in enumerate(buttons)]
    eqs = z3.Optimize()
    sums = [list() for _ in target]
    for x, b in zip(presses, buttons):
        eqs.add(x >= 0)
        for index in b:
            sums[index].append(x)
    for i, targ in enumerate(target):
        eqs.add(z3.Sum(sums[i]) == targ)
    eqs.minimize(z3.Sum(x for x in presses))
    eqs.check()
    soln = eqs.model()
    return sum(soln[x].as_long() for x in presses)

def main():
    with open('input10.txt') as fp:
        lines = [line.strip() for line in fp]

    lines_ = """[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}""".split('\n')

    if MULTIPROCESSING:
        import multiprocessing
        with multiprocessing.Pool(8) as p:
            res = p.imap_unordered(process_line, lines)
    else:
        res = map(process_line, lines)   
        
    import functools
    p1, p2 = functools.reduce((lambda p, q: (p[0]+q[0], p[1]+q[1])), res)
    print(p1)
    print(p2)

if __name__ == "__main__":
    MULTIPROCESSING = True
    main()
