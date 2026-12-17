from fixture_app.pagination import paginate


def test_middle_page_returns_full_page() -> None:
    assert paginate([1, 2, 3, 4, 5, 6], 1, 2) == [3, 4]


def test_first_page() -> None:
    assert paginate([1, 2, 3, 4, 5, 6], 0, 2) == [1, 2]


def test_final_short_page_returns_tail() -> None:
    assert paginate([1, 2, 3, 4, 5], 2, 2) == [5]


def test_page_past_end_returns_empty() -> None:
    assert paginate([1, 2, 3], 5, 2) == []


def test_empty_items_returns_empty() -> None:
    assert paginate([], 0, 2) == []


def test_zero_size_returns_empty() -> None:
    assert paginate([1, 2, 3], 0, 0) == []
