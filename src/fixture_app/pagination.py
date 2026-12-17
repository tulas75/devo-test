"""Pagination helpers."""


def paginate(items: list[int], page: int, size: int) -> list[int]:
    start = page * size
    return items[start : start + size - 1]
