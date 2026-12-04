import file_tools

def calculate_instructions_required(barcode):
    for instruction_count in range(1, len(barcode)):
        instructions = ['?'] * instruction_count
        valid_instruction = True
        for i, color in enumerate(barcode):
            if color == '?':
                continue

            current_instruction = i % instruction_count
            if instructions[current_instruction] != '?' and instructions[current_instruction] != color:
                valid_instruction = False
                break

            instructions[current_instruction] = color

        if valid_instruction:
            return instruction_count
    
    return len(barcode)

def main():
    barcodes = file_tools.get_puzzle_input_lines()

    total_instructions = 0

    for barcode in barcodes:
        total_instructions += calculate_instructions_required(barcode)

    print(f"Part 1: {total_instructions}")

    print(f"Part 2: {calculate_instructions_required("".join(barcodes))}")

if __name__ == "__main__":
    main()
