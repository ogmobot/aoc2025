# with thanks to https://www.cs.brandeis.edu/~storer/JimPuzzles/PACK/Pentominoes/LINKS/PentominoesNivasch.pdf

class SparseMatrix:
    def __init__(self):
        self.ones = set()
        self.numrows = 0
        self.cols = dict()
    def get(self, row, col):
        return ((row, col) in self.ones)
    def add_row(self, xs):
        for c, x in enumerate(xs):
            if x:
                self.ones.add((self.numrows, c))
                self.cols[c] = self.cols.get(c, list())
                self.cols[c].append(self.numrows)
        self.numrows += 1
        return
    def exact_cover_eliminate(self, row):
        # erase all columns where r contains a 1
        # and all rows that contain a 1 in any of those cols
        cols_to_remove = {c for (r, c) in self.ones
                            if r == row}
        rows_to_remove = set()
        for c in cols_to_remove:
            for r in self.cols.get(c, []):
                rows_to_remove.add(r)
        result = SparseMatrix()
        remaining_rows = {r for (r, _) in self.ones} - rows_to_remove
        remaining_cols = {c for (_, c) in self.ones} - cols_to_remove
        for i, r in enumerate(sorted(remaining_rows)):
            for j, c in enumerate(sorted(remaining_cols)):
                if (r, c) in self.ones:
                    result.ones.add((i, j))
                    result.cols[j] = result.cols.get(j, list())
                    result.cols[j].append(i)
            result.numrows += 1
        is_done = False
        if result.is_empty():
            is_done = (len(remaining_rows) + len(remaining_cols) == 0)
        return (is_done, result)
    def is_empty(self):
        return not bool(self.ones)
    def best_col(self, limit):
        #print(self.cols.items())
        return sorted(
            [(k, len(v)) for k, v in self.cols.items() if k < limit],
            key=(lambda pair: pair[1])
        )[0][0]
    def __repr__(self):
        buffer = []
        if self.ones:
            maxcol = max(c for (_, c) in self.ones)
            for r in range(self.numrows):
                buffer.append(' '.join(
                    ('1' if (r, c) in self.ones else '0')
                    for c in range(maxcol+1)))
            return 'SparseMatrix\n'+'\n'.join(buffer)
        else:
            return 'SparseMatrix\n(empty)'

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
    box = {
        (r, c): '.'
        for c in range(w)
        for r in range(h)
    }
    vals = [int(x) for x in reqtext.split()]
    #pieces = None
    #for i, val in enumerate(vals):
        #for _ in range(val):
            #pieces = (i, pieces) # lisp-style list
    return (box, vals)

def rotate(piece):
    maxr = max(r for r, _ in piece.keys())
    return {(c, maxr-r): piece[(r, c)] for (r, c) in piece.keys()}

def orientations(piece):
    # yield all eight orientations (rotations/flips)
    for _ in range(4):
        yield piece
        piece = rotate(piece)
    piece = {(c, r): piece[(r, c)] for (r, c) in piece.keys()}
    for _ in range(4):
        yield piece
        piece = rotate(piece)
    return

def collides(box, piece, topleft):
    topr, topc = topleft
    for (r, c) in piece.keys():
        #if piece[(r, c)] == '#' and box.get((topr+r, topc+c), '#') != '.':
        if box.get((topr+r, topc+c), '#') != '.':
            return True
    return False

def place_pattern(box, piece, topleft, symbol):
    topr, topc = topleft
    for (r, c) in piece.keys():
        #if piece[(r, c)] == '#':
            box[(topr+r, topc+c)] = symbol
    return

def solve_slow(box, all_pieces, reqs, i=0):
    # naive recursive algo -- try every orientation in every spot
    #print(reqs)
    while i < len(reqs) and reqs[i] == 0:
        i += 1
    if i >= len(reqs):
        return True
    reqs[i] -= 1
    for o in all_pieces[i]:
        for topleft in box.keys():
            if not collides(box, o, topleft):
                place_pattern(box, o, topleft, str(i))
                if solve_slow(box, all_pieces, reqs, i):
                    #print_grid(box)
                    return True
                place_pattern(box, o, topleft, '.') # un-place shape
    reqs[i] += 1
    return False

def exact_cover(matrix):
    # It'd be best to pick the column with the fewest 1s...
    # Just pick 0 for now.
    col = 0
    for (r, c) in matrix.ones:
        if c != col: continue
        done, newmat = matrix.exact_cover_eliminate(r)
        if newmat.is_empty():
            return done
        else:
            return exact_cover(newmat)
    return False

def partial_cover(matrix, npieces):
    # we don't need every square covered, but we *do* need to use every piece...
    # pieces go *before* grid in matrix.
    #print(f'{npieces=}')
    #print(f'{matrix=}')
    if npieces == 0:
        return True
    else:
        col = matrix.best_col(npieces)
        for r in matrix.cols[col]:
            # This row represents placing the pentomino in col 0
            # into a position with the given cells covered.
            #print(f'eliminating {r=}')
            done, newmat = matrix.exact_cover_eliminate(r)
            if newmat.is_empty():
                if npieces == 1:
                    return True
                else:
                    continue
            if partial_cover(newmat, npieces - 1):
                return True
        return False

def solve(box, all_pieces, reqs):
    # number of columns = number of pieces + number of cells
    # number of rows = number of ways to place each pentomino
    # Each row has a 1 in the spaces covered by that arrangement,
    # plus a 1 in the col that indicates that pentomino
    #print('solve')
    mat = SparseMatrix()
    boxkeys = sorted(box.keys())
    pieces_needed = []
    for i, amount in enumerate(reqs):
        for _ in range(amount):
            pieces_needed.append(all_pieces[i])
    all_rows = []
    '''
    for pi, current_pieces in enumerate(pieces_needed):
        for o in current_pieces:
            for tli, topleft in enumerate(boxkeys):
                if not collides(box, o, topleft):
                    place_pattern(box, o, topleft, '#')
                    row = (
                        [(i == pi) for i, _ in enumerate(pieces_needed)]
                    +
                        [(box[i] == '#') for i in boxkeys]
                    )
                    if not any(row == r for r in all_rows):
                        mat.add_row(row)
                    place_pattern(box, o, topleft, '.') # un-place shape
    '''
    total_piece_area = sum(len(p[0]) for p in pieces_needed)
    if total_piece_area > len(box):
        return False
    return True
    # ERIIIIIIIC!
    #elif total_piece_area < len(box):
        #return partial_cover(mat, sum(reqs))
    #else:
        #return exact_cover(mat)

def print_grid(grid):
    minr = min(r for r, _ in grid.keys())
    maxr = max(r for r, _ in grid.keys())
    minc = min(c for _, c in grid.keys())
    maxc = max(c for _, c in grid.keys())
    for r in range(minr, maxr+1):
        for c in range(minc, maxc+1):
            print(grid.get((r, c), '?'), end='')
        print()
    print()
    
m = SparseMatrix()
m.add_row([0, 0, 1, 0, 1, 1, 0])
m.add_row([1, 0, 0, 1, 0, 0, 1])
m.add_row([0, 1, 1, 0, 0, 1, 0])
m.add_row([1, 0, 0, 1, 0, 0, 0])
m.add_row([0, 1, 0, 0, 0, 0, 1])
m.add_row([0, 0, 0, 1, 1, 0, 1])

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
        all_shapes = {k: list(orientations(p)) for k, p in shapes.items()}
        box, piecereq = parse_req(line)
        boxen = [box]
        piecereqs = [piecereq]
        for line in fp:
            box, piecereq = parse_req(line)
            boxen.append(box)
            piecereqs.append(piecereq)

    import itertools
    argslist = zip(boxen, itertools.repeat(all_shapes), piecereqs)   
    #'''
    import time
    START = time.time()
    res = []
    for i, args in enumerate(argslist):
        #print(len(args[0]), args[2])
        res.append(solve(*args))
        #print(f'solved {i+1:3}/{len(boxen)} ({res[-1]}) {time.time()-START:.2}')
    '''
    import multiprocessing
    with multiprocessing.Pool(4) as p:
        res = p.starmap(solve, argslist)
    '''
    
    print(sum(res))
