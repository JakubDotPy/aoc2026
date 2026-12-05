import argparse
import os.path

import pytest

import support

INPUT_TXT = os.path.join(os.path.dirname(__file__), 'input.txt')

# NOTE: paste test text here
INPUT_S_0 = """\
#...#
.....
.....
.....
#...#
"""
EXPECTED_0 = 1
INPUT_S_1 = """\
.#..#
.....
.....
.#..#
.....
"""
EXPECTED_1 = 1
INPUT_S_2 = """\
.....
.....
.##..
.##..
.....
"""
EXPECTED_2 = 1
INPUT_S_3 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""
EXPECTED_3 = 1
INPUT_S_4 = """\
#..#
.##.
.##.
#..#
"""
EXPECTED_4 = 2
INPUT_S_5 = """\
#...#
.....
..#.#
.....
#.#.#
"""
EXPECTED_5 = 2
INPUT_S_6 = """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
EXPECTED_6 = 2
INPUT_S_7 = """\
.##..
.##.#
.....
#.##.
..##.
"""
EXPECTED_7 = 2
INPUT_S_8 = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""
EXPECTED_8 = 5
INPUT_S_9 = """\
#####
#####
#####
#####
#####
"""
EXPECTED_9 = 30


def compute(s: str) -> int:
    coords = support.parse_coords_hash(s)
    w, h = max(x for x, y in coords), max(y for x, y in coords)

    squares = 0

    for x, y in coords:
        for d in range(1, min(w - x, h - y) + 1):
            squares += {(x + d, y + d), (x + d, y), (x, y + d)}.issubset(coords)
    return squares


# @pytest.mark.solved
@pytest.mark.parametrize(
    ('input_s', 'expected'),
    (
        (INPUT_S_0, EXPECTED_0),
        (INPUT_S_1, EXPECTED_1),
        (INPUT_S_2, EXPECTED_2),
        (INPUT_S_3, EXPECTED_3),
        (INPUT_S_4, EXPECTED_4),
        (INPUT_S_5, EXPECTED_5),
        (INPUT_S_6, EXPECTED_6),
        (INPUT_S_7, EXPECTED_7),
        (INPUT_S_8, EXPECTED_8),
        (INPUT_S_9, EXPECTED_9),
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
