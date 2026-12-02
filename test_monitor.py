import os

import monitor


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_ignored_paths():
    assert monitor.ignored(".git/config") is True
    assert monitor.ignored("__pycache__/filewatch.pyc") is True
    assert monitor.ignored("notes.tmp") is True
    assert monitor.ignored(".hidden.txt") is True
    assert monitor.ignored("sub/notes.txt") is False
    assert monitor.ignored("notes.txt") is False


def test_scan_skips_ignored(tmp_path):
    write(tmp_path / ".git" / "config", "git stuff")
    write(tmp_path / "temp.tmp", "temp")
    write(tmp_path / "notes.txt", "real file")
    result = monitor.scan(str(tmp_path))
    assert "notes.txt" in result
    assert ".git/config" not in result
    assert "temp.tmp" not in result


def test_scan_finds_subfolders(tmp_path):
    write(tmp_path / "sub" / "inner.txt", "nested")
    result = monitor.scan(str(tmp_path))
    assert os.path.join("sub", "inner.txt") in result


def test_log_writes_line(tmp_path, capsys):
    log_file = str(tmp_path / "changes.log")
    monitor.log("ALERT: notes.txt was modified at 2026-12-02 12:00:00", log_file)
    assert "ALERT: notes.txt was modified" in capsys.readouterr().out
    assert "ALERT: notes.txt was modified" in open(log_file).read()
