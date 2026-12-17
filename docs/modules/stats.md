---
title: Statistics helpers
tags: [stats, api]
module: fixture_app.stats
ticket_id: DEVO-1
updated_at: '2026-12-17'
---

# Statistics helpers

Small pure helpers for numeric summaries of a list of floats.

## mean

`mean(values: list[float]) -> float` returns the arithmetic mean of `values`.

- **Non-empty input**: divides `sum(values)` by `len(values)`.
- **Empty input**: returns `0.0` from an early guard — it never raises `ZeroDivisionError`.

The return type is always `float`, including for empty input (`0.0`, not `0`); callers that
use the value in typed dicts such as `dict[str, float]` rely on this.

```python
from fixture_app.stats import mean

mean([1.0, 2.0, 3.0])  # 2.0
mean([])               # 0.0
```

### Callers and pitfalls

- `fixture_app.api.summary(values)` calls `mean(values)` directly, so `summary([])` returns
  `{"count": 0.0, "mean": 0.0}` instead of crashing.
- Do not add a separate empty check in callers; the guard lives in `mean()` so every caller
  gets the same behaviour.
- Behaviour change note: code that previously relied on `mean([])` raising `ZeroDivisionError`
  would no longer see an exception. No such caller exists in the repository today.

## Testing

Tests live in `tests/test_stats.py` and run with `python -m pytest -q`. Both the non-empty
case (`test_mean`) and the empty-input case (`test_mean_empty_input`) are covered, including
the `float` return type.
