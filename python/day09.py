orig_vertices = []
with open('input09.txt') as fp:
    for line in fp:
        a, b = line.split(",")
        orig_vertices.append((int(a), int(b)))

vertices_ = [
    (7,1),
    (11,1),
    (11,7),
    (9,7),
    (9,5),
    (2,5),
    (2,3),
    (7,3)
]

def make_compress(vals):
    xs = sorted(vals)
    compressor = dict()
    decompressor = dict()
    i = 0
    compressor[xs[0]] = i
    decompressor[i] = xs[0]
    for x in xs[1:]:
        if x in compressor: continue
        if x - 1 in compressor:
            i += 1 # ensure this value stays adjacent
        else:
            i += 2 # ensure a gap remains
        compressor[x] = i
        decompressor[i] = x
    return (compressor, decompressor)

xc, xd = make_compress(x for x, _ in orig_vertices)
yc, yd = make_compress(y for _, y in orig_vertices)

vertices = [(xc[x],yc[y]) for x, y in orig_vertices]
get_area = (lambda a, b:
                (abs(xd[a[0]]-xd[b[0]])+1)*(abs(yd[a[1]]-yd[b[1]])+1))

import itertools
rects = [(a, b) for a, b in itertools.combinations(vertices, 2)]

## part 1 globals are done ##

def h_or_v(edge):
    a, b = edge
    if a[0] == b[0]: return 'v'
    if a[1] == b[1]: return 'h'
    raise ValueError('invalid edge')

EDGES = [(a, b) for a, b in zip(vertices, vertices[1:])]
EDGES.append((vertices[-1], vertices[0]))
HORIZONTALS = set()
VERTICALS = set()
for e in EDGES:
    if h_or_v(e) == 'h':
        HORIZONTALS.add(e)
    else:
        VERTICALS.add(e)

## part 2 globals are done ##

def _get_area(a, b):
    width = abs(a[0]-b[0])+1
    height = abs(a[1]-b[1])+1
    return width * height

def is_in_order(a, b, c):
    return ((a <= b and b <= c) or (a >= b and b >= c))

def lies_on_edge(e, p):
    if e in HORIZONTALS:
        if p[1] != e[0][1]: return False
        left, right = e[0][0], e[1][0]
        return is_in_order(left, p[0], right)
    if e in VERTICALS:
        if p[0] != e[0][0]: return False
        top, bottom = e[0][1], e[1][1]
        return is_in_order(bottom, p[1], top)

def is_internal(p):
    #####
    #....
    #.@..
    #....
    #....
    crosses = 0
    for v in VERTICALS:
        if v[0][0] <= p[0]:
            bottom, top = v[0][1], v[1][1]
            if bottom > top: bottom, top = top, bottom
            if bottom < p[1] and p[1] <= top:
                crosses += 1
    return (crosses % 2 != 0)

def contains(p):
    return (is_internal(p) or any(lies_on_edge(e, p) for e in EDGES))

def fits_inside(rect):
    a, b = rect
    minx = min(a[0], b[0])
    maxx = max(a[0], b[0])
    miny = min(a[1], b[1])
    maxy = max(a[1], b[1])
    if any((not contains(p)) for p in [(minx,miny),(minx,maxy),(maxx,miny),(maxx,maxy)]):
        return False
    for x in range(minx, maxx+1):
        if not contains((x, miny)): return False
        if not contains((x, maxy)): return False
    for y in range(miny, maxy+1):
        if not contains((minx, y)): return False
        if not contains((maxx, y)): return False
    return True


def main():
    points = [
        (lambda t: (int(t[0]),int(t[1])))(line.split(","))
        for line in text.split("\n")
    ]
    xc, xd = make_compress(x for x, _ in points)
    yc, yd = make_compress(y for _, y in points)

    compressed = [(xc[x],yc[y]) for x, y in points]
    get_area = (lambda a, b:
                (abs(xd[a[0]]-xd[b[0]])+1)*(abs(yd[a[1]]-yd[b[1]])+1))
    import itertools
    return max(get_area(*rect) for rect in itertools.combinations(compressed, 2))

# part 1
rects.sort(key=(lambda r: get_area(*r)), reverse=True)
print(get_area(*rects[0]))

# part 2
# Assume the biggest rectangle will lie near the longest edges,
# because the input looks like this >:(
#              ########
#     #########        #########
#  ###                          ###
# #                                #
# ################################ #
#                                # #
# ################################ #
# #                                #
#  ###                          ###
#     #########         ########
#              #########

longest_edges = sorted(
    EDGES,
    key=(lambda e: (lambda a, b: abs(a[0]-b[0])+abs(a[1]-b[1]))(e[0], e[1])),
    reverse=True
)[:2]
good_vertices = []
for e in longest_edges:
    good_vertices.extend(e)
rects = [(a, b) for a, b in rects
         if (a in good_vertices or b in good_vertices)]
# (original attempt was to just search all the rectangles this way...
# but it was taking forever.)

for i, r in enumerate(rects):
    if fits_inside(r):
        print(get_area(*r))
        break

# takes ~20s
# Nvm, a lot faster with compresssed coords!
