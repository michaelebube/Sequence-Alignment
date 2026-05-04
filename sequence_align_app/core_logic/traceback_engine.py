"""Traceback helpers for producing aligned sequences and highlighted paths."""

from .alignment_engine import ScoreGrid


def locate_peak_score_cell(grid: ScoreGrid) -> tuple[int, int]:
    """Return the coordinates of the highest scoring cell in a grid."""
    best_row = 0
    best_column = 0
    best_score = grid[0][0]["score"]

    for row_index, row in enumerate(grid):
        for column_index, cell in enumerate(row):
            if cell["score"] > best_score:
                best_row = row_index
                best_column = column_index
                best_score = cell["score"]

    return best_row, best_column


def reconstruct_alignment_path(
    sequence_1: str,
    sequence_2: str,
    grid: ScoreGrid,
    alignment_mode: str,
) -> dict[str, str | int]:
    """Trace through the grid, mark path cells, and return the final alignment."""
    if alignment_mode == "local":
        row_index, column_index = locate_peak_score_cell(grid)
    else:
        row_index = len(sequence_1)
        column_index = len(sequence_2)

    alignment_score = int(grid[row_index][column_index]["score"])
    aligned_1: list[str] = []
    aligned_2: list[str] = []

    while row_index > 0 or column_index > 0:
        cell = grid[row_index][column_index]
        pointer = cell["pointer"]
        cell["is_path"] = True

        if alignment_mode == "local" and (cell["score"] == 0 or pointer is None):
            break

        if pointer == "diag":
            aligned_1.append(sequence_1[row_index - 1])
            aligned_2.append(sequence_2[column_index - 1])
            row_index -= 1
            column_index -= 1
        elif pointer == "up":
            aligned_1.append(sequence_1[row_index - 1])
            aligned_2.append("-")
            row_index -= 1
        elif pointer == "left":
            aligned_1.append("-")
            aligned_2.append(sequence_2[column_index - 1])
            column_index -= 1
        else:
            break

    grid[row_index][column_index]["is_path"] = True

    return {
        "aligned_seq_1": "".join(reversed(aligned_1)),
        "aligned_seq_2": "".join(reversed(aligned_2)),
        "alignment_score": alignment_score,
    }
