import pytest
from bubble_sort import buble_sort
from quick_sort import quick_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from heap_sort import heap_sort
all_algorithms = [buble_sort, quick_sort, insertion_sort, merge_sort,heap_sort]
test_data = [
    ([3, 1, 2], [1, 2, 3]),
    ([10, -1, 5, 8], [-1, 5, 8, 10]),
    ([], []),
    ([1], [1]),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5])
]
@pytest.mark.parametrize("sort_func", all_algorithms)
@pytest.mark.parametrize("input_arr, expected", test_data)
def test_sorting_algorithms(sort_func, input_arr, expected):
    data_copy = input_arr.copy()
    assert sort_func(data_copy) == expected