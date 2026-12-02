from collections import Counter
import math

with open("./inputs/in1.txt") as file:
    count = Counter([line.strip() for line in file])
count_sorted = sorted(count.items(), key=lambda x: x[1])

part1 = math.prod([int(x) for x, _ in count_sorted[-3:]])
part2 = math.prod([int(x) for x, _ in count_sorted[:3]])
print(f"The answer to part 1 is {part1}")
print(f"The answer to part 2 is {part2}")
