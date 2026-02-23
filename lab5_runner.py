from lab5_lists import (
    reverse_items,
    apply_discount_to_prices,
    are_all_lists_equal,
    select_range_with_step,
    merge_and_sort_lists,
    pop_min_item,
    build_2d_report,
)
from lab5_tuples import merge_tuples, tuple_types, tuple_contains
from lab5_dicts import (
    count_values,
    update_value,
    count_key_in_dicts,
    find_in_nested_dict,
)


def run_all_lab5_functions() -> None:
    """Run all lab 5 functions."""

    items = ["A", "B", "C"]
    print("Reversed:", reverse_items(items))

    prices = [100.0, 50.0]
    print("Discounted:", apply_discount_to_prices(prices, 10))

    print("Lists equal:", are_all_lists_equal([1, 2], [1, 2]))

    print("Slice:", select_range_with_step([1, 2, 3, 4], 0, 4, 2))

    print("Merged:", merge_and_sort_lists([3, 1], [2]))

    numbers = [5, 1, 3]
    print("Pop min:", pop_min_item(numbers))

    table = build_2d_report([1, 2], ["A"], fill_value=None)
    print("2D report:", table)

    tpl = merge_tuples((1, 2), (3,))
    print("Merged tuple:", tpl)
    print("Tuple types:", tuple_types(tpl))
    print("Contains 2:", tuple_contains(tpl, 2))

    data = {"a": 1, "b": {"c": 2}}
    print("Count values:", count_values(data))
    print("Update:", update_value(data, "a", 10))
    print("Key count:", count_key_in_dicts("a", data))
    print("Find nested:", find_in_nested_dict(data, 2))
