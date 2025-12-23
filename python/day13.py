import math
BASE_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

def make_primes(limit):
    primes = BASE_PRIMES
    v = max(primes)
    if v % 2 == 0:
        v += 1
    while v < limit:
        v += 2
        is_prime = True
        for p in BASE_PRIMES:
            if p * p > v:
                break
            if v % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(v)
    return primes

PRIMES = make_primes(10**6)
print('made some primes')

def prime_factors(n):
    factors = []
    for p in PRIMES:
        while n % p == 0 and n > 1:
            n //= p
            factors.append(p)
    if n != 1:
        if max(PRIMES) * max(PRIMES) < n:
            print(f'warning - more factors may remain ({n})')
        factors.append(n)
    return factors

def find_factors(n):
    # not including 1
    ps = prime_factors(n)
    if not ps: return {1}
    res = set()
    for i, p in enumerate(ps):
        res.add(p)
        rest = math.prod(ps[i+1:])
        for q in find_factors(rest):
            res.add(p * q)
    return res

def amplitude(h, x):
    crit_index = x // h
    dist = x - (crit_index * h)
    if crit_index % 2 == 0:
        return dist
    else:
        return h - dist

def total_amp(hs, x):
    return sum(amplitude(h, x) for h in hs)

def get_maxima(h, limit):
    x = h
    while x <= limit:
        yield x
        x += (2*h)
    return

def find_local_max(f, x, dx):
    while dx > 0:
        mid = f(x)
        right = f(x+dx)
        if right > mid:
            x += 1
            continue
        left = f(x-dx)
        if left > mid:
            x -= 1
            continue
        dx -= 1
    return (x, mid)

input_val = 281474976710841
input_val = int(input("Input: "))
#input_val = 13

# part 1
val = input_val - 1
divisor = 2
harmonics = []
for divisor in find_factors(val):
    if divisor % 2 != 0: continue
    if val % divisor == 0:
        quarterwave = input_val // divisor
        harmonics.append(quarterwave)
        #total += quarterwave
        #print(quarterwave)

print(sum(harmonics))

# part 2

harmonics.sort(reverse=True)
best = 0
for h in harmonics:
    for maximum in get_maxima(h, val):
        f = (lambda x: total_amp(harmonics, x))
        x, test_val = find_local_max(f, maximum, 11)
        if test_val > best:
            best = test_val
            print(f'{x=} {best=}')
print('switching to random')
import random
for _ in range(10**5):
    x = random.randint(1, val)
    f = (lambda x: total_amp(harmonics, x))
    x, test_val = find_local_max(f, x, 11)
    if test_val > best:
        best = test_val
        print(f'{x=} {best=}')

# input of 281474976710825 doesn't have p2 of 192579381566880
# input of 281474976710737 doesn't have p2 of 242517259260380
#                                          or 242522227207136
