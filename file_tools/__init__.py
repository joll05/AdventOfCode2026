import fileinput

def get_raw_puzzle_input():
    puzzle_input = ""
    for line in fileinput.input():
        puzzle_input += line
    return puzzle_input

def get_puzzle_input_lines(rstrip=True):
    output = []
    for line in fileinput.input():
        if rstrip:
            output.append(line.rstrip())
        else:
            output.append(line)
    return output

def parse_puzzle_input(function):
    lines = get_puzzle_input_lines()
    return list(map(function, lines))

def get_puzzle_input_grid():
    grid_list = parse_puzzle_input(lambda line: list(line))
    size = (len(grid_list[0]), len(grid_list))
    return (grid_list, size)