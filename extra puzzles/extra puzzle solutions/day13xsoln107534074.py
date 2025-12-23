# This is really cool thanks! D: I think I'm misunderstanding. My logic is the numbers are 1,2,3,4 so in order to have each stack display that you have to stack them on a duplicate side, so it has to be a pair of sides that both have duplicate numbers?

from collections import Counter
data = """
cube 1: 1 3 4 2 4 3
cube 2: 1 3 2 4 4 2
cube 3: 2 3 2 2 4 1
cube 4: 1 3 2 3 4 1
"""
cubes = [[int(x) for x in row.split(":")[1].split()] \
         for row in data.strip().splitlines()]
pairs = [[0,2],[1,3],[4,5]]
res = 1
for cube in cubes:
    count = Counter(cube)
    for i,j in pairs:
        if (cube[i] == cube[j] and count[cube[i]] > 2) or \
           (count[cube[i]] > 1 and count[cube[j]] > 1):
            res *= cube[i]*cube[j]
print(res) # 3456