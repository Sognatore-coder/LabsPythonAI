import re

with open("input.txt", "r") as f:
    nums = list(map(int, re.findall(r"-?\d+", f.read())))

pos = sum(1 for x in nums if x > 0)
neg = sum(1 for x in nums if x < 0)
zero = sum(1 for x in nums if x == 0)

with open("output.txt", "w") as f:
    f.write(f"{len(nums)}\n")
    if pos:
        f.write(f"1 {pos} ")
    if neg:
        f.write(f"-1 {neg} ")
    if zero:
        f.write(f"0 {zero}")