import heapq
import itertools

def get_adj(coord):
    r, c = coord
    return [
        (r+1, c), (r-1, c),
        (r, c+1), (r, c-1)
    ]

def dijk(grid, start):
    visited = dict()
    xq = [(0, start)]
    while xq:
        dist, curr = heapq.heappop(xq)
        if curr in visited: continue
        visited[curr] = dist
        for adj in get_adj(curr):
            if grid.get(adj) == 0:
                heapq.heappush(xq, (dist+1, adj))
    return visited

BUGGED = False
def make_dist_matrix(grid, nodes):
    res = dict()
    for node in nodes:
        dists = dijk(grid, node)
        for target in nodes:
            if target != node:
                # Original example text listed a time of 86 seconds,
                # and a part 1 solution of 2917.
                res[(node, target)] = dists[target] + (1 if BUGGED else 0)
    return res

def solve_tsp(dists, start):
    nodes = list({a for a, b in dists.keys() if a != start})
    best = sum(dists.values())
    for internal_order in itertools.permutations(nodes):
        path = [start] + list(internal_order) + [start]
        path_length = 0
        for a, b in itertools.pairwise(path):
            path_length += dists[(a, b)]
        if path_length < best:
            best = path_length
    return best


example = '''5E235774224
703S0000004
60434680503
4060007S602
20707055403
30008000004
44577420106
4S500000207
30408042207
20008000007
32468864466'''

grid = dict()
sushi = []
with open('input14.txt') as fp:
    #for r, line in enumerate(example.split('\n')):
    for r, line in enumerate(fp):
        for c, x in enumerate(line.strip()):
            if x == 'E':
                eric = (r, c)
                grid[(r, c)] = 0
            elif x == 'S':
                sushi.append((r, c))
                grid[(r, c)] = 0
            else:
                grid[(r, c)] = int(x)

# part 1
dists = make_dist_matrix(grid, [eric]+sushi)
print(solve_tsp(dists, eric))
