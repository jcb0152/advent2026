import collections
filename = "input-01.txt"

with open(filename, "r") as in_file:
    data = [x for x in in_file.read().split("\n") if x]

values = collections.Counter(data)
high = 1
for num, count in values.most_common(3):
    high *= int(num)

low = 1
for num, count in values.most_common()[:-4:-1]:
    low *= int(num)
    
print(high)
print(low)
