boxes = []
with open('input08.txt') as fp:
    for line in fp:
        a, b, c = line.split(",")
        boxes.append((int(a), int(b), int(c)))

def dist2(a, b):
    return sum((i-j)**2 for i, j in zip(a, b))


import dataclasses
@dataclasses.dataclass
class SetNode:
    point: tuple
    parent: object
    size: int

# union find (much faster than repeatedly iterating through a list...)
def unify(p, q):
    root_p = p
    while root_p.parent != None:
        root_p = root_p.parent
    root_q = q
    while root_q.parent != None:
        root_q = root_q.parent
    if root_p != root_q:
        if root_p.size < root_q.size:
            root_p.parent = root_q
            root_q.size += root_p.size
        else:
            root_q.parent = root_p
            root_p.size += root_q.size
    return max(root_p.size, root_q.size)

import heapq
import itertools
pairs = []
for p in itertools.combinations(boxes, 2):
    heapq.heappush(pairs, (dist2(*p), p))

circuits = {b: SetNode(b, None, 1) for b in boxes}
counter = 0
res = 0
while res < len(circuits):
    _, (p, q) = heapq.heappop(pairs)
    res = unify(circuits[p], circuits[q])
    counter += 1
    if counter == 1000:
        sizes = sorted(s.size for s in circuits.values() if s.parent == None)
        print(sizes[-1]*sizes[-2]*sizes[-3])
print(p[0]*q[0])
