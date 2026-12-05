import argparse
import itertools
import os.path
from collections import Counter
from itertools import takewhile

import pytest
import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')

# NOTE: paste test text here
INPUT_S_0 = """\
rybryb
"""
EXPECTED_0 = 32
INPUT_S = """\
vrvbvg
"""
EXPECTED = 33
INPUT_S_2 = """\
groovyyoyo
"""
EXPECTED_2 = 55
INPUT_S_3 = """\
roygbvroygbvroygbv
"""
EXPECTED_3 = 103


def compute(s: str) -> int:
    pattern = itertools.cycle('roygbv')

    next(pattern)  # the robot is standing on this red; skip it

    traveled = 0
    for goto in sorted(s.strip(), key='rvbgyo'.index):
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
