"""Tiny API surface used by the Sentry fixture stack trace."""

from fixture_app.stats import mean


def summary(values: list[float]) -> dict[str, float]:
    return {
        "count": float(len(values)),
        "mean": mean(values),
    }
