# Roshan Email Triage Assistant

Sorts Roshan Microfinance emails into four queues: loan application, repayment,
complaint, general. Unsure emails are flagged for human review.

## Confidence and Human Review

Confidence threshold: **0.75**

An email is marked `needs_review: true` if its confidence is below 0.75, if the
model says it is unsure, or if the model reply cannot be read.
All other emails are auto-assigned.

## Summary

<!-- summary start -->
Total emails: 66

Auto-assigned: 60

Flagged for review: 6
<!-- summary end -->

## How to run

1. Get a free API key from Groq.
2. `export GROQ_API_KEY=your_key` (never save the key in a file)
3. `python scripts/classify_emails.py`

Results are saved in `results.json`. To start again, delete that file.

## Test emails

`data/vague_emails.json` has six deliberately unclear emails to test the review flag.

## Triage page

A web page that lists the sample emails with subject, queue, summary, confidence and review
flag, with a filter for emails that need review. All emails shown are sample data.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 and use **All emails** / **Needs review** to filter.
No API key is needed to view the page.

The page reads `results.json`, which `scripts/classify_emails.py` (Task 2) creates. The subject
is the first line of each stored email. The page shows `needs_review` as stored.

To run the tests: `python -m pytest`
