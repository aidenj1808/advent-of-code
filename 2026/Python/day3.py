with open("./inputs/in3.txt") as file:
    grid = [line.strip() for line in file.read().split()]

ROWS = len(grid)
COLS = len(grid[0])
part1 = 0
part2 = 0
for row in range(ROWS):
    for col in range(COLS):
        if grid[row][col] == ".":
            continue

        for right in range(1, COLS - col):
            for down in range(min(ROWS - row - right, col + 1)):
                if grid[row + right + down][col + right - down] == '#' and \
                    grid[row + right][col - down] == '#' and \
                    grid[row + down][col + right] == '#':
                    if down == 0:
                        part1 += 1
                    part2 += 1

print(f"The answer to part 1 is {part1}")
print(f"The answer to part 2 is {part2}")
