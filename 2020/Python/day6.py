with open("./inputs/in6.txt") as file:
    groups = file.read().split("\n\n")
    groups = [group.split() for group in groups]


part1 = 0
part2 = 0
for people in groups:
    all_questions = set()
    questions_everyone_asked = set(people[0])
    for questions in people:
        questions_everyone_asked &= set(questions)
        for question in questions:
            all_questions.add(question)

    part1 += len(all_questions)
    part2 += len(questions_everyone_asked)
    
print(f"The answer to part 1 is {part1}")
print(f"The answer to part 2 is {part2}")

