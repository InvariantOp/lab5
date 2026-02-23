from typing import Any


def merge_tuples(*tuples: tuple[Any, ...]) -> tuple[Any, ...]:
    """Merge multiple tuples."""
    result: tuple[Any, ...] = ()
    for tpl in tuples:
        result += tpl
    return result


def tuple_types(data: tuple[Any, ...]) -> tuple[type, ...]:
    """Return tuple of element types."""
    return tuple(type(item) for item in data)


def tuple_contains(data: tuple[Any, ...], value: Any) -> bool:
    """Check if tuple contains value."""
    return value in data
