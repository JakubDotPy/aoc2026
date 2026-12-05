import argparse
import itertools
import os.path
from itertools import takewhile

import pytest
import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')

# NOTE: paste test text here
INPUT_S_0 = """\
obbvb
"""
EXPECTED_0 = 16
INPUT_S = """\
roygbv
"""
EXPECTED = 11
INPUT_S_2 = """\
vbgyor
"""
EXPECTED_2 = 30
INPUT_S_3 = """\
vvvvvv
"""
EXPECTED_3 = 35


def compute(s: str) -> int:
    pattern = itertools.cycle('roygbv')

    next(pattern)  # the robot is standing on this red; skip it

    traveled = 0
    for goto in s.strip():
        traveled += sum(1 for _ in takewhile(goto.__ne__, pattern)) + 1
    return traveled


# @pytest.mark.solved
@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S_0, EXPECTED_0),
        (INPUT_S, EXPECTED),
        (INPUT_S_2, EXPECTED_2),
        (INPUT_S_3, EXPECTED_3),
    ),
)
def test(input_s: str, expected: int) -> None:
    assert compute(input_s) == expected


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('data_file', nargs='?', default=INPUT_TXT)
    args = parser.parse_args()

    with open(args.data_file) as f, support.timing():
        print(compute(f.read()))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
