vals = []
with open('input02.txt') as fp:
    for line in fp.read().split(","):
        a, b = line.split("-")
        vals.append((int(a), int(b)))

# grug brain solution
'''
def invalid1(x):
    s = str(x)
    if len(s) % 2 != 0: return False
    return s[:len(s)//2] == s[len(s)//2:]

def invalid2(x):
    s = str(x)
    for i in range(1, len(s)//2 + 1):
        if len(s) % i == 0:
            for j in range(i, len(s), i):
                if s[j:j+i] != s[:i]:
                    break
            else:
                return True
    return False

total1 = 0
total2 = 0
for a, b in vals:
    # embarrassingly parallelisable
    for i in range(a, b+1):
        if invalid1(i):
            total1 += i
        if invalid2(i):
            total2 += i
print(total1)
print(total2)
# ~1.5s
'''

# massively over-engineered solution
import itertools
import multiprocessing

def binsearch(vals, target):
    lo, hi = 0, len(vals)
    while lo < hi:
        mid = (lo + hi) // 2
        if vals[mid] > target:
            hi = mid
        elif vals[mid] < target:
            lo = mid + 1
        else:
            lo = mid
            hi = mid
    return lo

def solve(pair, invalids, ps):
    rangebot, rangetop = pair
    lowest = binsearch(invalids, rangebot)
    highest = binsearch(invalids, rangetop)
    # For small inputs, it's faster to just start at `lowest` and iterate up
    # (instead of using partial sums)
    if highest <= lowest: return 0
    if lowest == 0:
        return ps[highest-1]
    else:
        return ps[highest-1]-ps[lowest-1]

def per_cpu(vals, invalids):
    invalids = sorted(invalids)
    ps = list(itertools.accumulate(invalids))
    return sum(solve(pair, invalids, ps) for pair in vals)

if __name__ == "__main__":
    invalids1 = set()
    invalids2 = set()
    LIMIT = 10
    for copies in range(2, LIMIT+1):
        for ndigits in range(1, (LIMIT//2)+1):
            if copies * ndigits > LIMIT: break
            for unit in range(10**(ndigits-1), 10**ndigits):
                i = 0
                for _ in range(copies):
                    i = (i*(10**ndigits)) + unit
                invalids2.add(i)
                if copies == 2:
                    invalids1.add(i)
    # the invalids2 set is only 101088 elements long (at LIMIT=10)
    
    with multiprocessing.Pool(processes=2) as pool:
        res = pool.starmap(
            per_cpu,
            zip(itertools.repeat(vals), [invalids1, invalids2]))
        for part in res:
            print(part)

    # ~0.15s
