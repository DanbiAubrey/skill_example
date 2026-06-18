"""Tiny greeter library used by the ampopt e2e demo."""
from __future__ import annotations


def greet(name: str) -> str:
    """Return a greeting for a single name."""
    return f"Hello, {name.strip()}!"


def greet_many(names: list[str]) -> list[str]:
    """Return greetings for a list of names."""
    return [greet(name) for name in names]

# (placeholder)
