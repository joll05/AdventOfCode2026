import file_tools
from collections import Counter

MAP = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def main():
    puzzle_input = file_tools.get_raw_puzzle_input().rstrip()
    print(f"Part 1: {part1(puzzle_input)}")
    print(f"Part 2: {part2(puzzle_input)}")

def part1(puzzle_input):
    current_position = 0

    for char in puzzle_input:
        offset = MAP[char]
        base = current_position - (current_position % 6)
        next_position = base + offset
        if next_position > current_position:
            current_position = next_position
        else:
            current_position = next_position + 6

    return current_position

ORDER = ["r", "v", "b", "g", "y", "o"]

def part2(puzzle_input):
    counter = Counter(puzzle_input)
    reordered = ""
    for color in ORDER:
        reordered += color * counter[color]
    return part1(reordered)

if __name__ == "__main__":
    main()

