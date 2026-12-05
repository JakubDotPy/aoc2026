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
.#...
....#
.....
#....
...#.
"""
EXPECTED_1 = 1
INPUT_S_2 = """\
..#..
.....
#...#
.....
..#..
"""
EXPECTED_2 = 1
INPUT_S_3 = """\
....#..
.......
#......
.......
......#
.......
..#....
"""
EXPECTED_3 = 1
INPUT_S_4 = """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
EXPECTED_4 = 6
INPUT_S_5 = """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
EXPECTED_5 = 6
INPUT_S_6 = """\
#.###
.##.#
##.##
.#.#.
.##.#
"""
EXPECTED_6 = 5
INPUT_S_7 = """\
#######
#######
#######
#######
#######
#######
#######
"""
EXPECTED_7 = 196


def compute(s: str) -> int:
    coords = support.parse_coords_hash(s)

    squares = 0

    for x, y in coords:
        for bx, by in coords:
            dx, dy = bx - x, by - y
            # point to next and take square that would be "bottom lefT"
            if dx > 0 and dy >= 0:
                squares += {(bx - dy, by + dx), (x - dy, y + dx)}.issubset(coords)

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
