---
title: Pagination helpers
tags: [pagination, api]
module: fixture_app.pagination
ticket_id: DEVO-2
updated_at: '2026-12-17'
---

# Pagination helpers

Small pure helper for slicing a list of integers into fixed-size pages.

## paginate

`paginate(items: list[int], page: int, size: int) -> list[int]` returns the items of the
zero-based `page` when each page holds up to `size` items.

- `page` is **0-based**: the slice starts at `start = page * size`.
- The slice ends at `start + size`, so a full page returns exactly `size` items.
- Standard Python slice semantics apply; no clamping or validation is added.

| Situation | Result |
| --- | --- |
| Full middle page, e.g. `paginate([1,2,3,4,5,6], 1, 2)` | `[3, 4]` |
| First page, e.g. `paginate([1,2,3,4,5,6], 0, 2)` | `[1, 2]` |
| Short final page, e.g. `paginate([1,2,3,4,5], 2, 2)` | `[5]` |
| Page past the end, e.g. `paginate([1,2,3], 5, 2)` | `[]` |
| Empty `items` | `[]` |
| `size == 0` (or negative) | `[]` |

```python
from fixture_app.pagination import paginate

paginate([1, 2, 3, 4, 5, 6], 1, 2)  # [3, 4]
paginate([1, 2, 3, 4, 5], 2, 2)     # [5]
paginate([1, 2, 3], 5, 2)           # []
```

### Callers and pitfalls

- There are no callers in the repository yet, so the signature and `list[int]` type hints can be
  treated as the stable public contract for future callers.
- Every page holds up to `size` items — do not compensate for a shorter page in callers; a short
  page only occurs at the tail of `items`.
- Do not add clamping or validation to `paginate` (for example raising on an out-of-range
  `page`); the empty-list behaviour is part of the contract callers rely on.
- Before changing this module or its tests, read the `pagination-helpers` skill at
  `.agents/skills/pagination-helpers/SKILL.md`.

## Testing

Tests live in `tests/test_pagination.py` and run with `python -m pytest -q`. They cover the full
middle page (`test_middle_page_returns_full_page`), the unaffected first page, the short final
page (`test_final_short_page_returns_tail`), a page past the end, empty `items`, and `size == 0`.
