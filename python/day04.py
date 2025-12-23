def getadj(coord):
    r, c = coord
    return [(r-1,c-1), (r-1,c), (r-1,c+1),
            (r  ,c-1),          (r  ,c+1),
            (r+1,c-1), (r+1,c), (r+1,c+1)]

grid = set()
with open('input04.txt') as fp:
    for r, line in enumerate(fp):
        for c, x in enumerate(line.strip()):
            if x == '@': grid.add((r, c))

part1 = None
part2 = 0
while True:
    accessible = set()
    for coord in grid:
        if sum((adj in grid) for adj in getadj(coord)) < 4:
            accessible.add(coord)
    if part1 == None:
        part1 = len(accessible)
        print(part1)
    if len(accessible):
        part2 += len(accessible)
        grid -= accessible
    else:
        break
print(part2)

# TODO visualise
