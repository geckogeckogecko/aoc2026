def part_one(puzzle_input):
    squares = 0
    for i in range(len(puzzle_input)):
        for j in range(len(puzzle_input[i])):
            if puzzle_input[i][j] == ".":
                continue
            if j == len(puzzle_input[i])-1:
                continue

            for k in range(j+1, len(puzzle_input[i])):
                diff = k - j
                if i + diff >= len(puzzle_input):
                    break

                if puzzle_input[i][k] == "#" and puzzle_input[i+diff][j] == "#" and puzzle_input[i+diff][k] == "#":
                    squares += 1

    return squares

def part_two(puzzle_input):
    squares = 0

    for row in range(len(puzzle_input)):
        for char in range(len(puzzle_input[row])):
            if puzzle_input[row][char] == "#":
                for next_row in range(row+1, len(puzzle_input)):
                    dy = next_row - row
                    for next_char in range(char+1, len(puzzle_input[next_row])):
                        dx = next_char - char
                        if (row+dx >= len(puzzle_input)) or (row+(dx+dy) >= len(puzzle_input)) or (char - dy < 0) or (char + (dx - dy) >= len(puzzle_input[next_row])) or (char + (dx - dy)) < 0:
                            continue
                        if puzzle_input[next_row][next_char] == "#" and puzzle_input[row+dx][char-dy] == "#" and puzzle_input[row + (dx + dy)][char + (dx - dy)] == "#":
                            squares += 1

    return squares


with open("day_input/day_three_input.txt") as f:
    puzzle_input = f.read().splitlines()

for i in range(len(puzzle_input)):
    puzzle_input[i] = list(puzzle_input[i])

print(part_one(puzzle_input) + part_two(puzzle_input))