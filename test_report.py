import os

import report


def test_parse_log_line(tmp_path):
    log_file = tmp_path / "changes.log"
    log_file.write_text("ALERT: notes.txt was modified at 2026-12-02 12:00:00\n")
    events = report.parse_log(str(log_file))
    assert len(events) == 1
    assert events[0]["file"] == "notes.txt"
    assert events[0]["type"] == "modified"
    assert events[0]["time"] == "2026-12-02 12:00:00"


def test_parse_log_skips_bad_lines(tmp_path):
    log_file = tmp_path / "changes.log"
    log_file.write_text("No changes detected.\nALERT: a.txt was added at 2026-12-02 12:00:01\nrandom line\n")
    events = report.parse_log(str(log_file))
    assert len(events) == 1
    assert events[0]["type"] == "added"


def test_parse_missing_log(tmp_path):
    events = report.parse_log(str(tmp_path / "nope.log"))
    assert events == []


def test_counts(tmp_path):
    log_file = tmp_path / "changes.log"
    log_file.write_text(
        "ALERT: a.txt was added at 2026-12-02 12:00:00\n"
        "ALERT: b.txt was modified at 2026-12-02 12:00:01\n"
        "ALERT: c.txt was deleted at 2026-12-02 12:00:02\n"
        "ALERT: d.txt was modified at 2026-12-02 12:00:03\n"
    )
    events = report.parse_log(str(log_file))
    total = report.counts(events)
    assert total["added"] == 1
    assert total["modified"] == 2
    assert total["deleted"] == 1


def test_write_markdown(tmp_path):
    log_file = tmp_path / "changes.log"
    log_file.write_text("ALERT: a.txt was added at 2026-12-02 12:00:00\n")
    events = report.parse_log(str(log_file))
    out = str(tmp_path / "integrity_report.md")
    report.write_markdown(events, out)
    text = open(out).read()
    assert "a.txt" in text
    assert "Added: 1" in text


def test_dashboard_shows_counts(tmp_path):
    import dashboard

    os.chdir(str(tmp_path))
    log_file = tmp_path / "changes.log"
    log_file.write_text("ALERT: a.txt was added at 2026-12-02 12:00:00\n")
    client = dashboard.app.test_client()
    page = client.get("/").data.decode()
    assert "Added: 1" in page
    assert "a.txt" in page
    assert "Latest changes" in page
