from collections import deque

def count_bags(graph, bag):
    if not graph[bag]:
        return 0
    return sum(quantity + quantity * count_bags(graph, contain_bag) for contain_bag, quantity in graph[bag])

with open("./inputs/in7.txt") as file:
    graph = {}
    reverse_graph = {}
    for line in file:
        line = line.strip()[:-1]
        bag, contains = line.split(" bags contain ")
        if contains == "no other bags":
            graph[bag] = []
            continue

        contains = contains.split(", ")
        graph[bag] = []
        for contain in contains:
            quantity, contain_bag = contain.split(maxsplit=1)
            contain_bag = " ".join(contain_bag.split()[:2])
            graph[bag].append((contain_bag, int(quantity)))
            if contain_bag not in reverse_graph:
                reverse_graph[contain_bag] = []
            reverse_graph[contain_bag].append(bag)

seen = set()
target = "shiny gold"
queue = deque([target])
while queue:
    current_bag = queue.popleft()
    if current_bag in seen:
        continue

    seen.add(current_bag)
    for contain_bag in reverse_graph.get(current_bag, []):
            queue.append(contain_bag)

        
part1 = len(seen) - 1
part2 = count_bags(graph, target)
print(f"The answer to part 1 is {part1}")
print(f"The answer to part 2 is {part2}")

