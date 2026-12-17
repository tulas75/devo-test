---
title: Statistics helpers
tags: [stats, api]
module: fixture_app.stats
---
# Statistics helpers

## mean

`mean(values)` returns the arithmetic mean of a list of floats. It divides `sum(values)` by
`len(values)`, so an empty input currently raises `ZeroDivisionError`.

## Testing

Tests live in `tests/test_stats.py` and run with `python -m pytest -q`.
