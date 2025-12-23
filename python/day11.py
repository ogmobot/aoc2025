import functools
import itertools
import math

@functools.cache
def count_paths(lookupfn, start, target):
    # can't hash a dict, but can hash a method pointer, lol
    if start == target: return 1
    return sum(count_paths(lookupfn, adj, target)
               for adj in (lookupfn(start) or []))

def count_all_paths(lookupfn, start, internals, target):
    return sum(
        math.prod(
            count_paths(lookupfn, p, q)
            for p, q in itertools.pairwise((start,)+order+(target,)))
        for order in itertools.permutations(internals))

def main():
    nodes = dict()
    with open("input11.txt") as fp:
        for line in fp:
            node, outputs = line.strip().split(": ")
            nodes[node] = outputs.split()
    
    print(count_paths(nodes.get, "you", "out"))
    print(count_all_paths(nodes.get, "svr", ("fft", "dac"), "out"))

if __name__ == "__main__":
    main()
