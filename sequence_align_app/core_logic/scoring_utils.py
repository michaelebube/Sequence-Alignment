"""Utilities for scoring pairwise sequence alignment moves."""

from typing import TypedDict


class ScoreSettings(TypedDict):
    """User-provided scoring values for alignment computation."""

    match: int
    mismatch: int
    gap: int


def score_symbol_pair(symbol_a: str, symbol_b: str, scores: ScoreSettings) -> int:
    """Return the substitution score for two sequence symbols."""
    return scores["match"] if symbol_a == symbol_b else scores["mismatch"]


def make_cell(score: int = 0, pointer: str | None = None) -> dict[str, int | str | bool | None]:
    """Create one dynamic-programming matrix cell."""
    return {"score": score, "pointer": pointer, "is_path": False}


def choose_best_transition(candidates: list[tuple[int, str | None]]) -> tuple[int, str | None]:
    """Choose the best scoring transition using stable priority order."""
    return max(candidates, key=lambda option: option[0])
