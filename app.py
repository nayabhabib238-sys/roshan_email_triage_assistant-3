"""Triage page: shows triaged sample emails with a review-only filter."""
import json
from pathlib import Path

from flask import Flask, render_template, request

RESULTS_FILE = Path(__file__).parent / "results.json"
REQUIRED = ("email", "queue", "summary", "confidence", "needs_review")

app = Flask(__name__)


def load_results(path=RESULTS_FILE):
    emails = json.loads(Path(path).read_text(encoding="utf-8"))
    for number, email in enumerate(emails, start=1):
        missing = [key for key in REQUIRED if key not in email]
        if missing:
            raise ValueError(f"Email {number} is missing: {', '.join(missing)}")
        if not isinstance(email["needs_review"], bool):
            raise ValueError(f"Email {number}: needs_review must be true or false")
        # The first line of the stored email text is its subject
        email["subject"] = email["email"].split("\n", 1)[0]
    return emails


@app.route("/")
def index():
    emails = load_results()
    flagged = [e for e in emails if e["needs_review"]]
    review_only = request.args.get("filter") == "review"
    return render_template(
        "index.html",
        emails=flagged if review_only else emails,
        total=len(emails),
        flagged_count=len(flagged),
        review_only=review_only,
    )


if __name__ == "__main__":
    app.run(debug=False)
