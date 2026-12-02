import file_tools
from collections import Counter

def main():
    IDs = file_tools.parse_puzzle_input(int)

    print(IDs[:10])

    counter = Counter(IDs)

    most_common = counter.most_common()

    part_1_result = 1

    for ID, count in most_common[:3]:
        part_1_result *= ID

    part_2_result = 1

    for ID, count in most_common[-3:]:
        part_2_result *= ID

    print(f"Part 1: {part_1_result}\nPart 2: {part_2_result}")

if __name__ == "__main__":
    main()