def is_valid_period(barcode, size):
    # Check each offset from 0 to size - 1
    for offset in range(size):
        expected_char = None
        for index in range(offset, len(barcode), size):
            char = barcode[index]
            if char != '?':
                if expected_char is None:
                    expected_char = char
                elif char != expected_char:
                    return False
    return True


def instructions_cost(barcode):
    # Base cases (preserved from Part 1)
    set_line = set(barcode)
    if len(set_line) == 1:
        return 1
    if len(set_line) == 2 and '?' in set_line:
        return 1

    # Test every possible period length from smallest to largest
    for size in range(1, len(barcode)):
        if is_valid_period(barcode, size):
            return size

    return len(barcode)


def main():
    with open('20261204.txt') as f:
        # Join all lines together without newlines/whitespace
        giant_barcode = "".join(line.strip() for line in f.readlines())

    solution = instructions_cost(giant_barcode)
    print(solution)


if __name__ == '__main__':
    main()
