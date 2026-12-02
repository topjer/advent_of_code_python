from utilities import load_file, load_file_single, timing_val
from pathlib import Path
from collections import Counter
CURRENT_FOLDER = Path(__file__).parent.resolve()

POSITION = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

def part_01(task_input) -> int:
    current_position = 1
    result = 0
    for waypoint in task_input:
        next_position = POSITION[waypoint]
        print(current_position, next_position)
        diff = next_position - current_position
        if diff <= 0:
            diff += 6
        current_position = next_position
        result += diff
    print(result)
    # put logic here
    return result


def part_02(task_input) -> int:
    result = 0
    order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    ordered = sorted(task_input, key=order.get)

    current_position = 1
    for waypoint in ordered:
        next_position = POSITION[waypoint]
        print(current_position, next_position)
        diff = next_position - current_position
        if diff <= 0:
            diff += 6
        current_position = next_position
        result += diff
    print(result)

    # put logic here
    return result

def parse_input(task_input):
    return task_input[0].strip()

@timing_val
def main():
    # task_input = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input2'))
    task_input = parse_input(load_file(CURRENT_FOLDER / 'input'))
    # result_part1 = part_01(task_input)
    # print(f"Outcome of part 1 is: {result_part1}.")
    result_part2 = part_02(task_input)
    print(f"Outcome of part 2 is: {result_part2}.")

if __name__ == '__main__':
    main()

def test_part1():
    content = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input'))
    result = part_01(content)
    # put test result here
    assert result == 16

def test_part2():
    # 5983 too high
    content = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input2'))
    result = part_02(content)
    # put test result here
    assert result == 33
