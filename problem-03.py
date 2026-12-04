import collections
import itertools

filename = "input-03.txt"

with open(filename, "r") as in_file:
    data = in_file.read().split("\n")

x_map = collections.defaultdict(list)
points = set()

for y, line in enumerate(data):
    for x, val in enumerate(line):
        if val == '#':
            x_map[x].append(y)
            points.add((x, y))

def part_1(x_map, points):
    num_squares = 0
    for x1, vals in x_map.items():
        for y1, y2 in itertools.combinations(vals, 2):
            edge = y2 - y1
            if edge < 0:
                edge *= -1
    
            x2 = x1 + edge
            if (x2, y1) in points and (x2, y2) in points:
                num_squares += 1
    return num_squares

def part_2(points):
    squares = set()
    for (x1, y1), (x2, y2) in itertools.combinations(points, 2):
        dx = x2 - x1
        dy = y2 - y1

        x3, y3 = x2 - dy, y2 + dx
        x4, y4 = x3 - dx, y3 - dy
        
        if (x3, y3) in points and (x4, y4) in points:
            vals = [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]
            vals.sort()
            squares.add(tuple(vals))
    return len(squares)

print(part_1(x_map, points))
print(part_2(points))
