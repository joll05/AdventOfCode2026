import file_tools

def main():
    grid, (width, height) = file_tools.get_puzzle_input_grid()

    total_squares = 0

    trees = set()

    for x1 in range(width):
        for y1 in range(height):
            if grid[y1][x1] == "#":
                trees.add((x1, y1))

                # Part 1
                # Top left corner has a tree
                for size in range(1, min(width - x1, height - y1)):
                    if grid[y1 + size][x1] == grid[y1][x1 + size] == grid[y1 + size][x1 + size] == "#":
                        # The three remaining corners have a tree
                        total_squares += 1

    print(f"Part 1: {total_squares}")

    # Part 2

    total_disjoint_squares = 0

    for x1, y1 in trees:
        for x2, y2 in trees:
            if (x1, y1) == (x2, y2):
                continue

            # Calculate the deltas of the line segment connecting the two trees
            dx, dy = x2 - x1, y2 - y1

            # Move clockwise and check if there is a tree on all the corners
            x3, y3 = x2 - dy, y2 + dx
            x4, y4 = x3 - dx, y3 - dy

            if (x3, y3) in trees and (x4, y4) in trees:
                total_disjoint_squares += 1/4

    print(f"Part 2: {total_disjoint_squares}")


if __name__ == "__main__":
    main()