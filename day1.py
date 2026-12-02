with open("day_input/day_one_input.txt") as f:
    puzzle_input = f.read().splitlines()

id_dict = {}

for line in puzzle_input:
    if line in id_dict:
        id_dict[line] += 1
    else:
        id_dict[line] = 1

sorted_dict = sorted(id_dict.items(), key=lambda x: x[1], reverse=True)
print(sorted_dict)