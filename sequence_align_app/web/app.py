"""Flask entry point for the sequence alignment web application."""

from flask import Flask, render_template, request

from sequence_align_app.core_logic.alignment_engine import (
    compute_global_alignment_matrix,
    compute_local_alignment_matrix,
)
from sequence_align_app.core_logic.scoring_utils import ScoreSettings
from sequence_align_app.core_logic.traceback_engine import reconstruct_alignment_path


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)

    @app.get("/")
    def index() -> str:
        """Render the alignment input form."""
        return render_template("index.html")

    @app.post("/align")
    def align_sequences() -> str:
        """Validate form data, run the selected alignment, and render results."""
        form_values = {
            "sequence_1": request.form.get("sequence_1", "").strip().upper(),
            "sequence_2": request.form.get("sequence_2", "").strip().upper(),
            "match_score": request.form.get("match_score", "1").strip(),
            "mismatch_penalty": request.form.get("mismatch_penalty", "-1").strip(),
            "gap_penalty": request.form.get("gap_penalty", "-2").strip(),
            "algorithm": request.form.get("algorithm", "global").strip(),
        }

        error_message = validate_submission(form_values)
        if error_message:
            return render_template("index.html", error_message=error_message, form_values=form_values)

        scores: ScoreSettings = {
            "match": int(form_values["match_score"]),
            "mismatch": int(form_values["mismatch_penalty"]),
            "gap": int(form_values["gap_penalty"]),
        }

        sequence_1 = form_values["sequence_1"]
        sequence_2 = form_values["sequence_2"]
        alignment_mode = form_values["algorithm"]

        if alignment_mode == "local":
            score_grid = compute_local_alignment_matrix(sequence_1, sequence_2, scores)
            algorithm_label = "Local Alignment (Smith-Waterman)"
        else:
            score_grid = compute_global_alignment_matrix(sequence_1, sequence_2, scores)
            algorithm_label = "Global Alignment (Needleman-Wunsch)"

        result = reconstruct_alignment_path(sequence_1, sequence_2, score_grid, alignment_mode)

        return render_template(
            "result.html",
            sequence_1=sequence_1,
            sequence_2=sequence_2,
            column_symbols=["-"] + list(sequence_2),
            row_symbols=["-"] + list(sequence_1),
            score_grid=score_grid,
            result=result,
            scores=scores,
            algorithm_label=algorithm_label,
        )

    return app


def validate_submission(form_values: dict[str, str]) -> str | None:
    """Return a user-friendly validation error, or None when input is valid."""
    if not form_values["sequence_1"] or not form_values["sequence_2"]:
        return "Please enter both sequences before running an alignment."

    if form_values["algorithm"] not in {"global", "local"}:
        return "Please choose a valid alignment algorithm."

    for field_name, label in [
        ("match_score", "match score"),
        ("mismatch_penalty", "mismatch penalty"),
        ("gap_penalty", "gap penalty"),
    ]:
        try:
            int(form_values[field_name])
        except ValueError:
            return f"The {label} must be a whole number."

    return None


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
