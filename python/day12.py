def parse_shape(fp):
    shape = dict()
    r = 0
    while (line := next(fp)) and line.strip():
        for c, x in enumerate(line.strip()):
            if x != '.':
                shape[(r, c)] = x
        r += 1
    return shape

def parse_req(line):
    boxtext, reqtext = line.strip().split(': ')
    w, h = [int(x) for x in boxtext.split('x')]
    box = int(w) * int(h)
    vals = [int(x) for x in reqtext.split()]
    return (box, vals)

def solve(box_size, pieces, reqs):
    total_size = sum(len(pieces[i]) * amount for i, amount in enumerate(reqs))
    return total_size <= box_size

if __name__ == "__main__":
    with open('input12.txt') as fp:
        # parse shapes
        shapes = dict()
        line = next(fp)
        while len(line.split()) < 2:
            i = int(''.join(s for s in line if s.isdigit()))
            shapedata = parse_shape(fp)
            line = next(fp)
            shapes[i] = shapedata
        box, piecereq = parse_req(line)
        boxen = [box]
        piecereqs = [piecereq]
        for line in fp:
            box, piecereq = parse_req(line)
            boxen.append(box)
            piecereqs.append(piecereq)

    import itertools
    argslist = zip(boxen, itertools.repeat(shapes), piecereqs)
    res = []
    res = [solve(*args) for args in argslist]
    print(sum(res))
