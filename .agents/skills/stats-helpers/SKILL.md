---
name: stats-helpers
description: Use when changing fixture_app.stats (statistics helpers) or its tests.
metadata:
  tracked_globs: "src/fixture_app/stats.py tests/test_stats.py"
---
# Statistics helpers

- `mean(values)` divides `sum(values)` by `len(values)`.
- `mean()` raises `ZeroDivisionError` on an empty list.
- Tests live in `tests/test_stats.py`; run `python -m pytest -q`.
