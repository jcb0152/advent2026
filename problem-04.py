import collections

filename = "input-04.txt"

with open(filename, "r") as in_file:
    data = in_file.read().split("\n")

colors = 'roygbv'

def check_line(line):
    start = len(set(line.replace('?', '')))

    if start == 0:
        # All '?'
        return 1
    
    for i in range(start, len(line) + 1):
        pattern = ['?']*i
        for j, val in enumerate(line):
            if val == '?':
                continue
            idx = j % len(pattern)
            if pattern[idx] == val:
                continue
            if pattern[idx] == '?':
                pattern[idx] = val
                continue
            pattern = None
            break
        if pattern is not None:
            return i

total_1 = 0
for line in data:
    total_1 += check_line(line)

print(total_1)

long = ''.join(data)
print(check_line(long))
