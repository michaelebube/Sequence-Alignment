"""Dynamic-programming matrix construction for sequence alignment."""

from .scoring_utils import ScoreSettings, choose_best_transition, make_cell, score_symbol_pair

ScoreCell = dict[str, int | str | bool | None]
ScoreGrid = list[list[ScoreCell]]


def build_score_grid(row_count: int, column_count: int) -> ScoreGrid:
    """Build an empty score grid with the required dictionary cell shape."""
    return [[make_cell() for _ in range(column_count)] for _ in range(row_count)]


def compute_global_alignment_matrix(
    sequence_1: str,
    sequence_2: str,
    scores: ScoreSettings,
) -> ScoreGrid:
    """Compute a global-alignment matrix using cumulative gap initialization."""
    row_count = len(sequence_1) + 1
    column_count = len(sequence_2) + 1
    grid = build_score_grid(row_count, column_count)

    for row_index in range(1, row_count):
        grid[row_index][0] = make_cell(row_index * scores["gap"], "up")

    for column_index in range(1, column_count):
        grid[0][column_index] = make_cell(column_index * scores["gap"], "left")

    for row_index in range(1, row_count):
        for column_index in range(1, column_count):
            pair_score = score_symbol_pair(
                sequence_1[row_index - 1],
                sequence_2[column_index - 1],
                scores,
            )

            # DP transition: substitution/match, deletion from sequence 2, insertion into sequence 1.
            candidates = [
                (grid[row_index - 1][column_index - 1]["score"] + pair_score, "diag"),
                (grid[row_index - 1][column_index]["score"] + scores["gap"], "up"),
                (grid[row_index][column_index - 1]["score"] + scores["gap"], "left"),
            ]
            best_score, best_pointer = choose_best_transition(candidates)
            grid[row_index][column_index] = make_cell(int(best_score), best_pointer)

    return grid


def compute_local_alignment_matrix(
    sequence_1: str,
    sequence_2: str,
    scores: ScoreSettings,
) -> ScoreGrid:
    """Compute a local-alignment matrix with zero-floor scoring."""
    row_count = len(sequence_1) + 1
    column_count = len(sequence_2) + 1
    grid = build_score_grid(row_count, column_count)

    for row_index in range(1, row_count):
        for column_index in range(1, column_count):
            pair_score = score_symbol_pair(
                sequence_1[row_index - 1],
                sequence_2[column_index - 1],
                scores,
            )

            # DP transition: local alignment may restart at zero when every extension hurts.
            candidates = [
                (0, None),
                (grid[row_index - 1][column_index - 1]["score"] + pair_score, "diag"),
                (grid[row_index - 1][column_index]["score"] + scores["gap"], "up"),
                (grid[row_index][column_index - 1]["score"] + scores["gap"], "left"),
            ]
            best_score, best_pointer = choose_best_transition(candidates)
            grid[row_index][column_index] = make_cell(int(best_score), best_pointer)

    return grid
