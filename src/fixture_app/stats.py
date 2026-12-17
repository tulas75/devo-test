"""Statistics helpers."""


def mean(values: list[float]) -> float:
    # The mean of an empty sequence is defined as 0.0.
    if not values:
        return 0.0
    total = sum(values)
    return total / len(values)
