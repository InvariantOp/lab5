from typing import Any, Sequence


def reverse_items(items: list[Any]) -> list[Any]:
    """Return reversed list."""
    return list(reversed(items))


def apply_discount_to_prices(
    prices: list[float],
    discount_percent: float,
) -> list[float]:
    """Apply discount to all prices."""
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be in [0, 100].")

    multiplier = 1 - discount_percent / 100

    for i, price in enumerate(prices):
        if price < 0:
            raise ValueError("Price cannot be negative.")
        prices[i] = round(price * multiplier, 2)

    return prices


def are_all_lists_equal(*lists: list[Any]) -> bool:
    """Return True if all lists are equal."""
    if len(lists) < 2:
        raise ValueError("Provide at least two lists.")
    first = lists[0]
    return all(lst == first for lst in lists[1:])


def select_range_with_step(
    items: Sequence[Any],
    start: int | None = None,
    stop: int | None = None,
    step: int = 1,
) -> list[Any]:
    """Return slice with custom step."""
    if step == 0:
        raise ValueError("step cannot be 0.")
    return list(items[slice(start, stop, step)])


def merge_and_sort_lists(*lists: list[Any]) -> list[Any]:
    """Merge lists and sort result."""
    merged: list[Any] = []
    for lst in lists:
        merged.extend(lst)
    return sorted(merged)


def pop_min_item(items: list[Any]) -> Any:
    """Remove and return minimum element."""
    if not items:
        raise ValueError("List cannot be empty.")
    minimum = min(items)
    items.remove(minimum)
    return minimum


def build_2d_report(
    *lists: list[Any],
    fill_value: Any = None,
    mode: str = "pad",
) -> list[list[Any]]:
    """Build 2D table from lists."""
    if not lists:
        return []

    lengths = [len(lst) for lst in lists]

    if mode not in {"pad", "zip"}:
        raise ValueError("mode must be 'pad' or 'zip'.")

    if mode == "zip":
        min_len = min(lengths)
        return [[lst[i] for lst in lists] for i in range(min_len)]

    max_len = max(lengths)
    table: list[list[Any]] = []

    for i in range(max_len):
        row: list[Any] = []
        for lst in lists:
            if i < len(lst):
                row.append(lst[i])
            else:
                row.append(fill_value)
        table.append(row)

    return table
