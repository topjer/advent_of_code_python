from utilities import load_file, load_file_single, timing_val
from pathlib import Path
from collections import Counter
CURRENT_FOLDER = Path(__file__).parent.resolve()

def part_01(task_input) -> int:
    cnt = Counter(task_input)
    result = 1
    for entry in cnt.most_common(3):
        result *= entry[0]
    # put logic here
    return result


def part_02(task_input) -> int:
    result = 1
    cnt = Counter(task_input)
    for entry in cnt.most_common()[-3:]:
        result *= entry[0]
    # put logic here
    return result

def parse_input(task_input):
    parsed = [int(entry.strip()) for entry in task_input]
    return parsed

@timing_val
def main():
    # task_input = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input'))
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
    assert result == 186276

def test_part2():
    content = parse_input(load_file(CURRENT_FOLDER / 'tests/test_input'))
    result = part_02(content)
    # put test result here
    assert result == 193050
