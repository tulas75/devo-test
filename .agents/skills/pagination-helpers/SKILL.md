---
name: pagination-helpers
description: Use when changing fixture_app.pagination (paginate helper) or its tests.
metadata:
  tracked_globs: "src/fixture_app/pagination.py tests/test_pagination.py"
---
# Pagination helpers

- `paginate(items: list[int], page: int, size: int) -> list[int]` returns up to `size` items from the 0-based `page`: `start = page * size`, slice `items[start : start + size]`. The slice end must be `start + size` (DEVO-2 fixed an off-by-one that returned `size - 1` items).
- Keep the no-validation contract: out-of-range pages, empty `items`, and `size <= 0` return `[]` via normal slice semantics. Do not add clamping or raising.
- No callers exist in the repo yet; keep the signature and `list[int]` type hints stable.
- Tests live in `tests/test_pagination.py` (plain-assert pytest, like `test_stats.py`); run `python -m pytest -q`.
