def range_contains(r, x):
    return (x >= r[0] and x <= r[1])

def range_concat(r1, r2):
    # I should set up a library for this sort of thing
    if range_contains(r1, r2[0]):
        return (r1[0], max(r1[1], r2[1]))
    elif range_contains(r1, r2[1]):
        return (min(r1[0], r2[0]), r1[1])
    # These aren't technically necessary...
    elif r1[1]+1 == r2[0]:
        return (r1[0], r2[1])
    elif r2[1]+1 == r1[0]:
        return (r2[0], r1[1])
    else:
        return None

def count_contained(r):
    return r[1] - r[0] + 1

with open('input05.txt') as fp:
    text = fp.read()
    rangetexts, idtext = text.split('\n\n')

ranges = []
for rangetext in rangetexts.strip().split('\n'):
    a, b = rangetext.split('-')
    ranges.append((int(a), int(b)))
idlist = [int(x) for x in idtext.strip().split('\n')]

total = 0
for idval in idlist:
    if any(range_contains(r, idval) for r in ranges):
        total += 1
print(total)

ranges.sort()
for _ in range(100):
    new_ranges = []
    while ranges:
        temp = ranges.pop()
        for r in ranges:
            cand = range_concat(r, temp)
            if cand != None:
                new_ranges.append(cand)
                ranges.remove(r)
                break
        else:
            new_ranges.append(temp)
    ranges = new_ranges

print(sum(count_contained(r) for r in ranges))
