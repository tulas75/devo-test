---
name: stats-helpers
description: Use when changing fixture_app.stats (statistics helpers) or its tests.
metadata:
  tracked_globs: "src/fixture_app/stats.py tests/test_stats.py"
---
# Statistics helpers

- `mean(values)` returns `0.0` for empty input (early return, no `ZeroDivisionError`), otherwise divides `sum(values)` by `len(values)`.
- Keep the return type `float` for all inputs (callers such as `api.summary` rely on it); return `0.0`, not `0`.
- Tests live in `tests/test_stats.py`; run `python -m pytest -q`.
