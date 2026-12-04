import itertools
import collections

filename = "input-02.txt"

with open(filename, "r") as in_file:
    data = in_file.read().strip()

current = 'r'
values = 'roygbv'
total_1 = 0

for val in data:
    step = values.index(val) - values.index(current)
    if step <= 0:
        step += len(values)
    total_1 += step
    current = val

nums = collections.Counter(data)
total_2 = 0

current = 'r'
for color in [values[0], *values[:0:-1]]:
    if color not in nums:
        continue
    step = values.index(color) - values.index(current)
    if step <= 0:
        step += len(values)
    total_2 += step
    total_2 += len(values) * (nums[color] - 1)
    current = color
    
print()
print(total_1)
print(total_2)
