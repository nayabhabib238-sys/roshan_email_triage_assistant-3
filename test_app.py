from app import app, load_results


def test_all_emails_listed():
    page = app.test_client().get("/").get_data(as_text=True)
    assert page.count('data-label="Subject"') == len(load_results())


def test_filter_shows_only_flagged():
    page = app.test_client().get("/?filter=review").get_data(as_text=True)
    flagged = sum(e["needs_review"] for e in load_results())
    assert page.count('data-label="Subject"') == flagged
    assert page.count('class="badge review"') == flagged
    assert 'class="badge ok"' not in page
