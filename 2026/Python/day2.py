from collections import Counter
with open("./inputs/in2.txt") as file:
    instructions = file.read().strip()

COLOURS = "roygbv"
colours_map = {colour: i for i, colour in enumerate(COLOURS)}

part1 = 0
position = 0
for instruction in instructions:
    target = colours_map[instruction]
    step = (target - position - 1) % 6 + 1
    part1 += step
    position = target

counts = Counter(instructions)
part2 = 0
position = 0
while any(counts.values()):
    best_colour, best_step = None, 0
    for colour, count in counts.items():
        if count == 0:
            continue

        target = colours_map[colour]
        step = (target - position - 1) % 6 + 1
        if step > best_step:
            best_colour, best_step = colour, step
    part2 += best_step
    position = colours_map[best_colour]
    counts[best_colour] -= 1
            
print(f"The answer to part 1 is {part1}")
print(f"The answer to part 2 is {part2}")
