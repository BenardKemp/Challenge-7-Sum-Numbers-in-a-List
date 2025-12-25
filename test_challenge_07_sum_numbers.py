import pytest

from challenge_7_Sum_Numbers_in_a_List import sum_numbers


@pytest.mark.parametrize(
    "numbers, expected",
    [
        ([1, 2, 3], 6),
        ([1.5, 2.5], 4.0),
        ([-1, 5, -2], 2),
        ([0, 0, 0], 0),
        ([10], 10),
        ([], 0),
    ],
)
def test_sum_numbers_valid_lists(numbers, expected):
    assert sum_numbers(numbers) == expected


@pytest.mark.parametrize(
    "bad_input",
    [
        "123",
        123,
        None,
        True,
        False,
        {"a": 1},
        (1, 2, 3),
    ],
)
def test_sum_numbers_rejects_non_list_input(bad_input):
    with pytest.raises(TypeError):
        sum_numbers(bad_input)


@pytest.mark.parametrize(
    "bad_list",
    [
        [1, "2", 3],
        [1, None, 3],
        [1, [], 3],
        [1, {}, 3],
        [1, object(), 3],
    ],
)
def test_sum_numbers_rejects_non_numeric_elements(bad_list):
    with pytest.raises(TypeError):
        sum_numbers(bad_list)
