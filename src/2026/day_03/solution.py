from utilities import load_file, load_file_single, timing_val,grid_parser
from pathlib import Path
CURRENT_FOLDER = Path(__file__).parent.resolve()

def part_01(task_input) -> int:
    result = 0
    number_rows = len(task_input)
    for row_nr, row in enumerate(task_input):
        if len(row) == 1:
            continue
        for i in range(0, len(row)):
            for j in range(i+1, len(row)):
                distance = row[j] - row[i]
                target_row_nr = row_nr + distance
                if target_row_nr >= number_rows:
                    continue
                target_line = task_input[row_nr + distance]
                if (row[i] in target_line) and (row[j] in target_line):
                    result += 1
    # put logic here
    return result


def part_02(task_input) -> int:
    """ We get a square if for a given point x,y and non-negative numbers a,b also
    (x+a, y+b), (x-b, y + a), (x + (a-b), y + (a+b))

    Assuming a grid nxn

    x+a < n -> a < n-x
    y+b < n -> b < n-y

    0 < x-b -> b < x
    y + a < n -> a < n-y

    x + (a-b) < n -> a - b < n - x
    y + a + b < n -> a + b < n - y

    z. bsp
    (x, y) = (1, 0)
    (a, b) = (3, 1)
    (-b, a) = (-1, 3)
    (a-b, a+b) = (2, 4)
    (0, 1), (1, 4), (4, 3), (3, 0)
    """
    result = 0
    number_rows = len(task_input)
    for y_root, row in enumerate(task_input):
        for x_root in row:
            root_element = (x_root, y_root)
            # print("root", root_element)
            for j in range(y_root, len(task_input)):
                for element in task_input[j]:
                    if element <= x_root:
                        continue
                    compared_element = (element, j)
                    # print(compared_element)
                    diff_x = element - x_root
                    diff_y = j - y_root
                    # root + (-diff_y, diff_x) must be inside
                    if x_root - diff_y < 0 or y_root + diff_x >= number_rows:
                        continue
                    if not (x_root - diff_y) in task_input[y_root + diff_x]:
                        continue
                    # root + (diff_x-diff_y, diff_x + diff_y) must be inside
                    if not 0 < x_root - diff_y + diff_x < number_rows or not y_root + diff_y + diff_x < number_rows:
                        continue
                    if not (x_root - diff_y + diff_x) in task_input[y_root + diff_x + diff_y]:
                        continue

                    # print("hit")
                    result += 1
    # put logic here
    return result

def parse_input(task_input):
    print(len(task_input))
    print(len(task_input[0].strip()))
    parsed_input = [
        [column for column, char in enumerate(line.strip()) if char == "#"] for line in task_input
    ]
    return parsed_input

@timing_val
def main():
    # task_input = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input2'))
    task_input = parse_input(load_file(CURRENT_FOLDER / 'input'))
    result_part1 = part_01(task_input)
    print(f"Outcome of part 1 is: {result_part1}.")
    result_part2 = part_02(task_input)
    print(f"Outcome of part 2 is: {result_part2}.")

if __name__ == '__main__':
    main()

def test_part1():
    content = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input'))
    result = part_01(content)
    # put test result here
    assert result == 0

def test_part2():
    content = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input'))
    result = part_02(content)
    # put test result here
    assert result == 0
