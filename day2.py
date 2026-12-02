def part_one(puzzle_input):
    pattern = "roygbv"
    distance_travelled = 0
    pointer = 0
    current = "r"

    for x in str(puzzle_input[0]):
        current = ""
        goal = x
        while current != goal:
            distance_travelled += 1
            pointer += 1
            if pointer == len(pattern):
                pointer = 0
            current = pattern[pointer]

    print(distance_travelled)

def part_two(puzzle_input):
    instruction_dict = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}
    for x in str(puzzle_input[0]):
        instruction_dict[x] += 1

    new_pattern = ""
    for y in instruction_dict.keys():
        new_pattern += y * instruction_dict[y]

    part_one([new_pattern])

with open("day_input/day_two_input.txt") as f:
    puzzle_input = f.read().splitlines()

part_two(puzzle_input)