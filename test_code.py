import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([3, 3, 1, 2], [1, 2, 3, 3]),
        ([], []),
        ([1], [1]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_does_not_modify_input():
    numbers = [5, 1, 4]

    bubble_sort(numbers)

    assert numbers == [5, 1, 4]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 4, -2], 20),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
