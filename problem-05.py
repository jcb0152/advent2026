import itertools
import collections

filename = "input-05.txt"

def apply(num, button):
    original = num
    if button == 'bksp':
        num = num[:-1]
        if not num:
            num = '0'
    elif button == 'oct':
        num = oct(int(num))[2:]
    elif '->' in button:
        a, _, b = button.partition('->')
        num = num.replace(a, b)
    elif button.startswith('/'):
        a = int(button.removeprefix('/'))
        num = str(int(num) // a)
    elif button.startswith('*'):
        a = int(button.removeprefix('*'))
        num = str(int(num) * a)
    elif button.isnumeric():
        num += button

    if len(num) <= 4:
        return num
    return original

with open(filename, "r") as in_file:
    data = in_file.read().split()

buttons = [button.removeprefix('[').removesuffix(']') for button in data]
buttons.append('')

def part_1(buttons):
    nums = set()
    for ops in itertools.product(buttons, repeat=3):
        value = '0'
        for op in ops:
            value = apply(value, op)
        if value:
            nums.add(int(value))

    return sum(nums)

def part_2(buttons):
    nums = set()
    nums.add(0)
    
    operations = collections.deque()
    for button in buttons:
        operations.append(('0', button))

    while operations:
        num, button = operations.popleft()
        value = apply(num, button)
        if int(value) in nums:
            continue
        nums.add(int(value))
        for op in buttons:
            operations.append((value, op))
    return sum(nums)

print(part_1(buttons))
print(part_2(buttons))
    
