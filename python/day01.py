with open('input01.txt') as fp:
    instr = [(line[0], int(line[1:])) for line in fp]

# full grug brain solution
# "every algorithm is O(1) when the input size is bounded"
x = 50
part1 = 0
part2 = 0
for d, amount in instr:
    if d == "R":
        for _ in range(amount):
            x += 1
            if x % 100 == 0: part2 += 1
    else:
        for _ in range(amount):
            x -= 1
            if x % 100 == 0: part2 += 1
    if x % 100 == 0:
        part1 += 1
print(part1)
print(part2)
