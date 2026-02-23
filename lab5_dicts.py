from typing import Any


def count_values(dictionary: dict[Any, Any]) -> int:
    """Return number of values."""
    return len(dictionary.values())


def update_value(
    dictionary: dict[Any, Any],
    key: Any,
    value: Any,
) -> dict[Any, Any]:
    """Update dictionary value."""
    dictionary[key] = value
    return dictionary


def count_key_in_dicts(
    key: Any,
    *dicts: dict[Any, Any],
) -> int:
    """Count how many dicts contain key."""
    return sum(1 for dct in dicts if key in dct)


def find_in_nested_dict(
    data: dict[Any, Any],
    target: Any,
) -> bool:
    """Search value in nested dictionary."""
    for value in data.values():
        if value == target:
            return True
        if isinstance(value, dict):
            if find_in_nested_dict(value, target):
                return True
    return False
